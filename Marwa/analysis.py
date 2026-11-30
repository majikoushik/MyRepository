# Module docstring: describes the shared extract-transform-load (ETL) and analysis logic.
# Deterministic means identical inputs should produce identical results.
"""Shared, deterministic ETL and analysis for the notebook and dashboard."""
# Import Path to construct portable file paths without hard-coding Windows or Linux
# separators.
from pathlib import Path
# Import the standard hashing library to verify file integrity using SHA-256.
import hashlib
# Import NumPy as np for numerical arrays, finite-value checks and numerical constants.
import numpy as np
# Import pandas as pd for tabular data, CSV operations, filtering and statistics.
import pandas as pd
# Import Matplotlib's plotting interface as plt to create figures for both applications.
import matplotlib.pyplot as plt

# __file__ points to this module; resolve obtains its absolute path and parent selects its
# directory, so paths do not depend on the notebook's current working directory.
ROOT = Path(__file__).resolve().parent
# The / operator joins Path components; this points to the unchanged source CSV.
RAW = ROOT / 'data/raw/insurance.csv'
# Set a separate output path so cleaning never overwrites the raw data.
CLEAN = ROOT / 'data/cleaned/insurance_cleaned.csv'
# List the seven expected source columns in the order used by the project.
FIELDS = ['age', 'sex', 'bmi', 'children', 'smoker', 'region', 'charges']
# Select genuinely numerical fields for conversion and correlations; category codes are not
# measurements.
NUMERIC = ['age', 'bmi', 'children', 'charges']
# Define allowed text values for sex and smoking status; these are dataset schema rules, not
# universal classifications.
CATEGORIES = {'sex': ['female', 'male'], 'smoker': ['no', 'yes'],
              # Complete the dictionary with the four expected region labels; unexpected
              # labels will be flagged.
              'region': ['northeast', 'northwest', 'southeast', 'southwest']}
# Define human-readable age-band labels in the same order as the cut boundaries below.
BANDS = ['18–29', '30–39', '40–49', '50–59', '60+']
# Associate each smoking category with a consistent hexadecimal chart colour.
COLORS = {'no': '#277D86', 'yes': '#BD613A'}


# Define a function whose optional path defaults to RAW, allowing tests to supply another CSV.
def read_raw(path=RAW):
    # Document that the function reads without modifying the source and reports actionable
    # errors.
    """Read source without writing to it; fail with an actionable message."""
    # Start exception handling around the potentially failing file read.
    try:
        # Parse the CSV into a pandas DataFrame and return it to the caller.
        return pd.read_csv(path)
    # Catch file-system, malformed CSV, encoding and empty-file errors; store the original
    # exception in exc.
    except (OSError, pd.errors.ParserError, UnicodeError, pd.errors.EmptyDataError) as exc:
        # Raise a clearer project-specific error; from exc preserves the underlying traceback
        # for debugging.
        raise ValueError(f'Cannot read {path}. Download the assigned CSV and check its format.') from exc


# Define a reusable function accepting a file path for integrity verification.
def digest(path):
    # Convert the path to a Path, read exact bytes, compute SHA-256 and return its hexadecimal
    # digest; even line-ending changes affect this hash.
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


# Define a function that accepts a DataFrame and produces a column-level quality profile.
def profile(df):
    # Build a DataFrame with dtype names as strings and counts of missing values (True values
    # summed per column).
    return pd.DataFrame({'dtype': df.dtypes.astype(str), 'missing': df.isna().sum(),
                         # Add distinct non-null counts using nunique (missing values excluded
                         # by default); pandas aligns these Series by column name.
                         'distinct_non_null': df.nunique()})


# Define the main transformation function; raw is the input DataFrame.
def clean_data(raw):
    # Document the policy: normalize labels, reject invalid rows, but retain identical valid
    # records.
    """Normalize labels, validate records, quarantine invalid rows, retain matches."""
    # Make a deep copy so modifications do not change the original DataFrame.
    df = raw.copy(deep=True)
    # Strip surrounding whitespace and convert column headers to lowercase for consistent
    # schema matching.
    names = df.columns.str.strip().str.lower()
    # Reject duplicate normalized names or a mismatch between actual and required column-name
    # sets; set comparison ignores order.
    if names.duplicated().any() or set(names) != set(FIELDS):
        # Stop with actual and expected columns so an incorrect source can be diagnosed.
        raise ValueError(f'Unexpected schema: {list(df.columns)}; expected {FIELDS}')
    # Assign the validated normalized names to the working DataFrame.
    df.columns = names
    # Select columns in canonical order and copy to avoid ambiguous view-versus-copy
    # assignments.
    df = df[FIELDS].copy()
    # Initialize a dictionary to record transformation counts for the audit.
    changed = {}
    # Loop over the keys of CATEGORIES, i.e. each categorical column.
    for col in CATEGORIES:
        # Convert values to pandas nullable string dtype; missing values remain missing rather
        # than becoming literal 'nan'.
        old = df[col].astype('string')
        # Remove surrounding spaces and lowercase each label to normalize formatting.
        df[col] = old.str.strip().str.lower()
        # Count changed labels: ne compares old and new, fillna(False) ignores missing
        # comparisons, sum counts True, int makes the result JSON-friendly.
        changed[col] = int(old.ne(df[col]).fillna(False).sum())
    # Loop through the four numerical columns.
    for col in NUMERIC:
        # Keep the pre-conversion Series for comparison with the converted values.
        old = df[col]
        # Convert numeric-looking text to numbers; errors='coerce' turns unparseable entries
        # into missing values for later validation.
        df[col] = pd.to_numeric(old, errors='coerce')
        # Count only newly introduced missing values: old.notna AND new.isna; pre-existing
        # nulls are not counted again.
        changed[col + '_new_nulls'] = int((old.notna() & df[col].isna()).sum())
    # Create an empty boolean-rule table with the same row index as the data.
    flags = pd.DataFrame(index=df.index)
    # Apply the finite-number rule independently to each numerical column.
    for col in NUMERIC:
        # Convert to float for np.isfinite; invert with ~ so NaN and positive/negative
        # infinity are flagged as invalid.
        flags[col + '_nonfinite'] = ~np.isfinite(df[col].astype(float))
    # Flag age outside the inclusive 18–120 project range OR fractional age (% 1 gives the
    # remainder); these are project assumptions.
    flags['age_rule'] = ~df.age.between(18, 120) | (df.age % 1 != 0)
    # Flag BMI that is not strictly positive; extreme positive values are reviewed later
    # rather than automatically rejected.
    flags['bmi_rule'] = ~(df.bmi > 0)
    # Flag negative or fractional dependant counts, since counts must be non-negative
    # integers.
    flags['children_rule'] = ~(df.children >= 0) | (df.children % 1 != 0)
    # Flag negative or missing charges; zero charges are allowed by the selected rule.
    flags['charges_rule'] = ~(df.charges >= 0)
    # Iterate through each category column and its list of allowed labels.
    for col, allowed in CATEGORIES.items():
        # isin tests membership; ~ marks values outside the permitted categories, including
        # missing values.
        flags[col + '_category'] = ~df[col].isin(allowed)
    # Reduce the rule table across columns (axis=1): a row is invalid if any rule is True.
    invalid = flags.any(axis=1)
    # Copy original, unnormalized values of invalid records for investigation rather than
    # silently deleting evidence.
    rejected = raw.loc[invalid].copy()
    # Insert source_row first; flatnonzero returns zero-based row positions, +2 accounts for
    # header and one-based numbering (record position, not necessarily physical line for
    # multiline CSV).
    rejected.insert(0, 'source_row', np.flatnonzero(invalid) + 2)
    # Check whether any rows failed validation before applying row-wise reason generation.
    if invalid.any():
        # For each invalid row r, select names of True rule flags from r.index and join them
        # with semicolons; axis=1 means apply per row.
        rejected['reason'] = flags.loc[invalid].apply(lambda r: '; '.join(r.index[r]), axis=1)
    # Handle the case when no invalid rows exist.
    else:
        # Create an empty text Series for the reason column so the rejected table still has a
        # consistent schema.
        rejected['reason'] = pd.Series(dtype=str)
    # Select valid rows by inverting invalid, copy them and reset row labels to sequential
    # integers without keeping the old index.
    cleaned = df.loc[~invalid].copy().reset_index(drop=True)
    # Check whether cleaning has left zero usable observations.
    if cleaned.empty:
        # Stop instead of producing misleading statistics or empty analysis from an entirely
        # invalid dataset.
        raise ValueError('No valid records remain; investigate source and validation rules.')
    # Assign integer types to age and children and floating-point types to BMI and charges,
    # after validation makes these conversions safe.
    cleaned = cleaned.astype({'age': 'int64', 'children': 'int64', 'bmi': 'float64', 'charges': 'float64'})
    # Use pd.cut to create age groups with boundaries 18, 30, 40, 50, 60 and infinity;
    # infinity makes the final band open-ended.
    cleaned['age_band'] = pd.cut(cleaned.age, [18, 30, 40, 50, 60, np.inf],
                                 # Apply the matching BANDS labels; right=False includes the
                                 # left boundary and excludes the right (e.g. 30 belongs to
                                 # 30–39); convert labels to nullable strings.
                                 labels=BANDS, right=False).astype('string')
    # Existing policy comment: Tukey outlier fences identify unusual records, not proof of
    # incorrect data.
    # Tukey fences flag unusual observations, not invalid observations.
    # Compute the 25th and 75th percentiles of charges and unpack them into Q1 and Q3.
    q1, q3 = cleaned.charges.quantile([.25, .75])
    # Calculate interquartile range, the spread of the middle 50% of observations.
    iqr = q3 - q1
    # Flag charges below Q1 minus 1.5 IQR or above Q3 plus 1.5 IQR; these flags are only
    # counted, not used to remove rows.
    outliers = (cleaned.charges < q1 - 1.5 * iqr) | (cleaned.charges > q3 + 1.5 * iqr)
    # Start the audit dictionary with counts of input, retained and excluded records for
    # reconciliation.
    audit = {'raw_rows': len(raw), 'cleaned_rows': len(cleaned), 'excluded_rows': len(rejected),
             # Count exact repeated raw rows beyond the first occurrence; this is not a count
             # of unique duplicate people.
             'raw_exact_repeat_excess': int(raw.duplicated().sum()),
             # Count matching cleaned rows across original fields; retain them because no
             # individual identifier proves they are duplicates.
             'cleaned_match_excess_retained': int(cleaned[FIELDS].duplicated().sum()),
             # Record how many unusual charge observations were retained.
             'charge_iqr_flags_retained': int(outliers.sum()),
             # Count BMI outside the inclusive 10–80 review interval; these are review flags,
             # not clinical diagnoses or exclusion rules.
             'bmi_review_flags_retained': int((~cleaned.bmi.between(10, 80)).sum()),
             # Unpack transformation counts and build one flag count per rule using a
             # dictionary comprehension; one row can trigger multiple rules.
             **changed, **{f'flag_{k}': int(v) for k, v in flags.sum().items()}}
    # Assert that every raw record is either retained or rejected; a mismatch signals a
    # programming error (assert can be disabled with Python -O).
    assert len(raw) == len(cleaned) + len(rejected)
    # Return three separate objects: cleaned DataFrame, rejected DataFrame and audit
    # dictionary.
    return cleaned, rejected, audit


# Define a function to save and reload cleaned data; default output location is CLEAN.
def load_roundtrip(cleaned, path=CLEAN):
    # Create the output directory and missing parents; exist_ok avoids errors if it already
    # exists.
    path.parent.mkdir(parents=True, exist_ok=True)
    # Write CSV without the pandas row index, which is not an original data field.
    cleaned.to_csv(path, index=False)
    # Reload the actual file; dictionary comprehension specifies nullable string types for
    # category fields and age_band, because CSV does not preserve dtype metadata.
    loaded = pd.read_csv(path, dtype={col: 'string' for col in [*CATEGORIES, 'age_band']})
    # Compare original and reloaded frames, including schema and values; allow tiny
    # floating-point differences (relative tolerance 1e-12, pandas default absolute
    # tolerance).
    pd.testing.assert_frame_equal(cleaned, loaded, check_exact=False, rtol=1e-12)
    # Return the verified reloaded data so subsequent analysis uses the persisted
    # representation.
    return loaded


# Define grouped descriptive statistics; groups can be one column name or a list of names.
def summary(df, groups):
    # Document that matching records are included and pandas std calculates sample standard
    # deviation (ddof=1).
    """Group counts include repeated rows; standard deviation is sample SD."""
    # Group records by requested categories, omit unobserved categorical combinations, sort
    # group keys and select charges as the measured variable.
    return (df.groupby(groups, observed=True, sort=True)['charges']
            # Calculate named aggregations: row count, arithmetic mean, median, sample SD,
            # minimum and maximum; SD is undefined for a group of size one.
            .agg(n='size', mean='mean', median='median', sd='std', minimum='min', maximum='max')
            # Move group labels out of the index into normal columns for plotting and
            # reporting.
            .reset_index())


# Define a reusable filter taking selected age bands, smoking categories and regions.
def filter_data(df, ages, smokers, regions):
    # Use isin for each selection and & for elementwise AND, so records must match all three
    # controls; return a copy to protect the original.
    return df.loc[df.age_band.isin(ages) & df.smoker.isin(smokers) & df.region.isin(regions)].copy()


# Define a function for overall and smoking-stratified correlation analysis.
def correlations(df):
    # Create the first one-row table for the entire selection, including its record count.
    return pd.concat([pd.DataFrame([{'group': 'all', 'n': len(df),
                                    # Calculate Pearson r between age and charges and between
                                    # BMI and charges; undefined correlations may be NaN.
                                    'age_r': df.age.corr(df.charges), 'bmi_r': df.bmi.corr(df.charges)}]),
                      # Create a second table using a dictionary for each smoking group,
                      # including its label, size and age correlation.
                      pd.DataFrame([{'group': k, 'n': len(g), 'age_r': g.age.corr(g.charges),
                                     # Calculate BMI correlation within each group; the
                                     # comprehension iterates over (group label, group
                                     # DataFrame) pairs. Stratification helps explore
                                     # confounding but does not establish causation.
                                     'bmi_r': g.bmi.corr(g.charges)} for k, g in df.groupby('smoker')])],
                     # Concatenate the two tables vertically and assign a fresh sequential
                     # index.
                     ignore_index=True)


# Define a function returning a management narrative; use neutral charge units unless the
# source confirms currency.
def narrative(df, unit='source charge units'):
    # Document that wording was AI-assisted, but numbers come from actual calculations rather
    # than invented constants.
    """AI-assisted wording; numeric claims calculated, not hard-coded."""
    # Check if the current filter selection contains no rows.
    if df.empty:
        # Return a helpful message immediately to avoid calculating meaningless summaries.
        return 'No records match these filters. Expand the selection.'
    # Start a list of narrative paragraphs using an f-string; :, adds thousands separators and
    # :,.2f formats mean charges to two decimal places.
    text = [f'This selection contains {len(df):,} records. Mean charges are {df.charges.mean():,.2f} '
            # Complete the paragraph with median charges and the supplied unit; adjacent
            # string literals concatenate automatically.
            f'and median charges are {df.charges.median():,.2f} ({unit}).']
    # Compute smoker-group summaries and use smoking labels as the index for direct lookups.
    s = summary(df, 'smoker').set_index('smoker')
    # Check that both yes and no categories are present before attempting their comparison.
    if {'yes', 'no'}.issubset(s.index):
        # Subtract mean non-smoker charges from mean smoker charges; this is an absolute
        # observed difference, not a percentage or causal effect.
        diff = s.loc['yes', 'mean'] - s.loc['no', 'mean']
        # Append a sentence showing smoker count; int converts the count to an integer for
        # display.
        text.append(f'Mean recorded charges for smokers ({int(s.loc["yes", "n"])} records) minus '
                    # Include the non-smoker count and formatted charge difference with units.
                    f'non-smokers ({int(s.loc["no", "n"])} records) equal {diff:,.2f} {unit}. '
                    # Explicitly qualify the contrast as observational rather than causal.
                    'This is an observed difference, not a causal effect.')
    # Handle selections where one smoking category is absent.
    else:
        # Explain why the between-group contrast cannot be calculated instead of treating an
        # absent group as zero.
        text.append('Only one smoking group is present; no between-group comparison is possible.')
    # Calculate age correlation only when there is more than one row; otherwise assign NumPy
    # NaN (undefined).
    age_r = df.age.corr(df.charges) if len(df) > 1 else np.nan
    # Do the same for BMI correlation; multiple rows alone do not guarantee nonzero variation.
    bmi_r = df.bmi.corr(df.charges) if len(df) > 1 else np.nan
    # Check both correlations are finite before reporting them numerically.
    if np.isfinite(age_r) and np.isfinite(bmi_r):
        # Append the age Pearson coefficient rounded to three decimal places.
        text.append(f'Age and BMI have Pearson correlations with charges of {age_r:.3f} '
                    # Add BMI coefficient and direct the reader toward smoking-stratified
                    # results and scatter plots.
                    f'and {bmi_r:.3f}, respectively. Review smoking-specific results and scatter plots '
                    # Complete the explanation that the coefficients measure linear
                    # associations.
                    'before interpreting these linear associations.')
    # Handle a selection with at least one undefined coefficient.
    else:
        # Explain that additional variation is needed; do not substitute zero for an undefined
        # correlation.
        text.append('One or more correlations are undefined in this selection; more variation is needed.')
    # Calculate regional statistics and sort by median in descending order to identify the
    # largest typical charge.
    r = summary(df, 'region').sort_values('median', ascending=False)
    # Only compare regional medians if more than one region is present.
    if len(r) > 1:
        # Use iloc[0] to retrieve the first sorted row and report its region and median; tied
        # highest values are not separately identified by this implementation.
        text.append(f'The highest regional median is {r.iloc[0]["region"]} ({r.iloc[0]["median"]:,.2f}); '
                    # Warn that overall regional differences should be examined within smoking
                    # groups.
                    'compare within smoking groups before interpreting regional differences.')
        # Calculate one summary row per observed region-and-smoking combination.
        strata = summary(df, ['region', 'smoker'])
        # Initialize a list to hold regional median ranges within smoking groups.
        spreads = []
        # Loop over smoking categories in the stratified summary table.
        for key, group in strata.groupby('smoker'):
            # Require at least two regions to calculate a meaningful regional range within
            # that smoking group.
            if len(group) > 1:
                # Subtract smallest regional median from largest regional median and format
                # the result with the group label.
                spreads.append(f'{key}: {group["median"].max()-group["median"].min():,.2f}')
        # Check whether any within-group ranges were successfully computed.
        if spreads:
            # Start a paragraph explaining what the ranges represent and their unit.
            text.append('Within-smoking-group regional median ranges (' + unit + ') are: '
                        # Join the ranges with semicolons and emphasize that these are
                        # unadjusted comparisons, not causal estimates.
                        + '; '.join(spreads) + '. These are unadjusted descriptive contrasts.')
    # Add a responsible-use recommendation: aggregate planning rather than individual pricing
    # decisions.
    text.append('Use these summaries for aggregate planning and further investigation, not individual pricing. '
                # State limitations of the expected source schema, including missing dates,
                # clinical history and coverage details.
                'Dates, clinical history and coverage detail are unavailable in the expected schema.')
    # Join paragraphs with two newline characters to make a readable Markdown-compatible
    # narrative.
    return '\n\n'.join(text)


# Define a chart factory taking a DataFrame, chart identifier and optional charge unit.
def chart(df, kind, unit='source charge units'):
    # Document that charts are based on the same validated selection as the statistics.
    """Return labelled Matplotlib figures for the same validated selection."""
    # Create a Figure and one Axes; figsize is in inches and constrained layout reduces
    # overlapping labels.
    fig, ax = plt.subplots(figsize=(8.5, 4.5), layout='constrained')
    # Check for zero matching records before attempting plotting operations.
    if df.empty:
        # Place a centered message, hide axes and return immediately; semicolons separate
        # three Python statements on this line.
        ax.text(.5, .5, 'No matching records', ha='center'); ax.set_axis_off(); return fig
    # Construct a consistent y- or x-axis charge label using the provided unit.
    charge_label = f'Recorded charges ({unit})'
    # Choose the histogram branch when kind matches 'histogram'.
    if kind == 'histogram':
        # Plot charge frequencies using 30 bins, teal bars and white edges; the chart shows
        # distribution, not a density estimate.
        ax.hist(df.charges, bins=30, color='#277D86', edgecolor='white')
        # Loop over two tuples containing statistic label, computed value and colour for mean
        # and median reference lines.
        for label, value, color in [('Mean', df.charges.mean(), '#BD613A'), ('Median', df.charges.median(), '#233A56')]:
            # Draw each vertical reference line with dashed style and a legend label.
            ax.axvline(value, label=label, color=color, linestyle='--')
        # Set axis labels and title, then show the legend (two statements separated by
        # semicolon).
        ax.set(xlabel=charge_label, ylabel='Number of records', title='Distribution of recorded charges'); ax.legend()
    # Choose the smoking comparison branch.
    elif kind == 'smoking':
        # Convert the smoking groupby iterator into a list so the same ordered groups can be
        # reused for boxes, labels and colours.
        groups = list(df.groupby('smoker', sort=True))
        # Pass each group's charge Series to boxplot; _ ignores the group label; patch_artist
        # enables filled boxes. Default whiskers use 1.5 IQR.
        bp = ax.boxplot([g.charges for _, g in groups], patch_artist=True)
        # Label one-based box positions with smoking category and sample size, so unequal
        # groups are visible.
        ax.set_xticks(range(1, len(groups)+1), [f'{k} (n={len(g)})' for k, g in groups])
        # Pair box patches with groups using zip and apply each smoking colour; _ ignores the
        # unused group data.
        for patch, (key, _) in zip(bp['boxes'], groups): patch.set_facecolor(COLORS[key])
        # Set the smoking box plot's title and axis labels.
        ax.set(xlabel='Smoking status (yes/no)', ylabel=charge_label, title='Charges by smoking status')
    # Choose the regional mean/median comparison branch.
    elif kind == 'region':
        # Generate regional summaries and create equally spaced numeric x positions with
        # np.arange.
        s = summary(df, 'region'); x = np.arange(len(s))
        # Plot mean bars offset left by 0.18 with width 0.36, teal colour and legend label.
        ax.bar(x-.18, s['mean'], .36, label='Mean', color='#277D86')
        # Plot median bars offset right by 0.18 with matching width, creating side-by-side
        # comparisons.
        ax.bar(x+.18, s['median'], .36, label='Median', color='#BD613A')
        # Label region positions with region name and sample size on a new line; zip pairs the
        # two summary columns.
        ax.set_xticks(x, [f'{k}\n(n={n})' for k, n in zip(s.region, s.n)])
        # Set title and charge axis label, then show legend to distinguish mean and median.
        ax.set(ylabel=charge_label, title='Regional comparison'); ax.legend()
    # Use the same scatter-plot branch for either age or BMI as the horizontal variable.
    elif kind in ('age', 'bmi'):
        # Iterate over smoking groups so each can have its own colour and legend entry.
        for key, g in df.groupby('smoker'):
            # Plot selected predictor against charges; s is marker area in points squared,
            # alpha=.55 makes overlaps more visible, and the label includes group size.
            ax.scatter(g[kind], g.charges, s=18, alpha=.55, label=f'{key} (n={len(g)})', color=COLORS[key])
        # Choose the appropriate x-axis label using a conditional expression; units are marked
        # expected rather than source-verified.
        ax.set(xlabel='Age (years, expected)' if kind == 'age' else 'BMI (kg/m², expected)', ylabel=charge_label,
               # Build the title with uppercase BMI or Age as appropriate, finish setting
               # labels and show the legend.
               title=f'{kind.upper() if kind == "bmi" else "Age"} versus recorded charges'); ax.legend()
    # Choose the numeric correlation heatmap branch.
    elif kind == 'heatmap':
        # Calculate the Pearson correlation matrix for numerical fields only; render it with
        # fixed -1 to +1 colour scale and a diverging colour map.
        c = df[NUMERIC].corr(); image = ax.imshow(c, vmin=-1, vmax=1, cmap='coolwarm')
        # Set x and y tick positions and label them with matrix column and row names
        # respectively.
        ax.set_xticks(range(len(c)), c.columns); ax.set_yticks(range(len(c)), c.index)
        # Loop over row positions of the correlation matrix.
        for i in range(len(c)):
            # Loop over columns and write each coefficient at its cell center to two decimals;
            # iloc indexes by integer position.
            for j in range(len(c)): ax.text(j, i, f'{c.iloc[i,j]:.2f}', ha='center', va='center')
        # Add a labelled colour scale and a title emphasizing that categories are excluded.
        fig.colorbar(image, ax=ax, label='Pearson r'); ax.set_title('Numeric correlations only')
    # Choose the regional comparison within smoking categories branch.
    elif kind == 'stratified':
        # Summarize each region/smoker combination, sort the observed region names and create
        # numerical bar positions.
        s = summary(df, ['region', 'smoker']); regions = sorted(df.region.unique()); x = np.arange(len(regions))
        # Loop over the two smoking categories with left and right offsets for grouped bars.
        for offset, key in [(-.18, 'no'), (.18, 'yes')]:
            # Filter summary rows for this smoking group, set region as index and reindex to
            # the common region order; missing combinations become NaN, not zero.
            group = s.loc[s.smoker == key].set_index('region').reindex(regions)
            # Draw median-charge bars for the current smoking group with its corresponding
            # colour.
            bars = ax.bar(x+offset, group['median'], .36, label=key, color=COLORS[key])
            # Pair each bar with its sample size for annotation.
            for bar, n in zip(bars, group.n):
                # Only annotate nonmissing group counts; position text at the bar's horizontal
                # center and upper edge, using an 8-point font.
                if pd.notna(n): ax.annotate(f'n={int(n)}', (bar.get_x()+bar.get_width()/2, bar.get_height()), ha='center', va='bottom', fontsize=8)
        # Label region ticks, set title and charge axis label, and display the smoking-group
        # legend.
        ax.set_xticks(x, regions); ax.set(ylabel=charge_label, title='Regional median within smoking groups'); ax.legend()
        # Add 18% vertical plotting margin to provide space for bar annotations.
        ax.margins(y=.18)
    # Handle a chart identifier that does not match any supported branch.
    else:
        # Close the unused figure to release resources, then raise a clear error identifying
        # the invalid chart name.
        plt.close(fig); raise ValueError(f'Unknown chart: {kind}')
    # For non-heatmaps add subtle horizontal gridlines and place them behind plotted data; the
    # heatmap already has its own visual cell structure.
    if kind != 'heatmap': ax.grid(axis='y', alpha=.18); ax.set_axisbelow(True)
    # Return the Figure object so Jupyter or Streamlit can display it without creating
    # separate plotting implementations.
    return fig


# Define a function to read a previously cleaned CSV, defaulting to CLEAN.
def read_cleaned(path=CLEAN):
    # Document that loading includes checks of schema, records and derived features.
    """Read the notebook output and revalidate schema, rows and feature values."""
    # Read the CSV and explicitly restore nullable string dtype for category columns and
    # age_band.
    loaded = pd.read_csv(path, dtype={col: 'string' for col in [*CATEGORIES, 'age_band']})
    # Compare the ordered column list with the seven source fields plus the derived age_band
    # field.
    if list(loaded.columns) != FIELDS + ['age_band']:
        # Reject unexpected, missing or misordered fields with a clear error.
        raise ValueError('Cleaned CSV has an unexpected schema.')
    # Run the same cleaning rules on original fields to independently reconstruct expected
    # cleaned data; _ discards the audit dictionary.
    expected, rejected, _ = clean_data(loaded[FIELDS])
    # Check whether revalidation rejected any rows that were supposed to be clean.
    if not rejected.empty:
        # Stop if invalid rows are discovered rather than feeding them into dashboard
        # calculations.
        raise ValueError('Cleaned CSV contains invalid rows.')
    # Compare reconstructed and loaded DataFrames, including derived age bands, with
    # floating-point tolerance; this checks consistency but not source truth.
    pd.testing.assert_frame_equal(expected, loaded, check_exact=False, rtol=1e-12)
    # Return the validated loaded DataFrame for use in the dashboard or notebook.
    return loaded
