# Module docstring: describes the purpose of this file. Run streamlit run app.py from the project
# root to start the dashboard.
"""Streamlit dashboard: launch from the project root."""
# Import Python’s standard JSON module to decode the source metadata file into a dictionary. No pip
# installation is needed for json.
import json
# Import Streamlit under its conventional alias st. Its functions create web widgets, layouts,
# messages and charts without writing HTML or JavaScript.
import streamlit as st
# Import Matplotlib pyplot as plt so we can release figure resources after displaying charts.
import matplotlib.pyplot as plt
# Import shared project settings and functions from the local analysis.py module (not an external
# package). ROOT is the project folder; RAW and CLEAN are CSV paths; BANDS defines age-group order.
# read_cleaned validates the processed CSV; digest computes its SHA-256 hash; filter_data selects
# records; summary aggregates charges; chart creates figures; correlations computes associations;
# narrative creates management text. RAW is imported but not used in this application. Sharing these
# functions keeps notebook and dashboard calculations consistent.
from analysis import ROOT, RAW, CLEAN, BANDS, read_cleaned, digest, filter_data, summary, chart, correlations, narrative

# Configure the browser tab title and icon and use the wide layout for side-by-side charts. This is
# called before other Streamlit UI commands for compatibility.
st.set_page_config(page_title='Healthcare Insurance | Cost Analysis', page_icon='📊', layout='wide')
# Render the main heading in the web page, distinct from the browser tab title.
st.title('Healthcare insurance | Recorded charge analysis')
# Show a short subtitle explaining that the dashboard supports planning, not causal conclusions or
# individual pricing decisions.
st.caption('Planning intelligence • Descriptive evidence, not causal or individual pricing advice')

# Decorator: Streamlit caches the return value of the function below for each combination of
# argument values. Widget changes rerun the script, so caching avoids repeatedly reading and
# validating unchanged data.
@st.cache_data
# Define a reusable loading function. path identifies the CSV; modified is the file modification
# timestamp and deliberately participates in the cache key even though the function body does not
# reference it. A changed timestamp causes a fresh load.
def prepare(path, modified):
    # Call the shared CSV reader/validator and return its DataFrame to the caller. The cached result
    # is data, not a web component.
    return read_cleaned(path)

# Use pathlib’s / operator to join ROOT with a relative file path. This avoids hard-coded Windows or
# Linux paths and locates metadata alongside project data.
meta_path = ROOT / 'data/source_metadata.json'
# Check both required files using Path.exists(). not reverses each Boolean; or means either missing
# file is sufficient to block the dashboard.
if not CLEAN.exists() or not meta_path.exists():
    # Display a user-friendly error rather than allowing a missing-file exception or using synthetic
    # test records as real evidence.
    st.error('Cleaned data and source metadata are required. Follow README.md; synthetic examples are not used here.')
    # Stop the current Streamlit script run immediately. Without this, subsequent lines would
    # attempt to read missing files.
    st.stop()
# Start a try block around metadata parsing, integrity validation and dataset loading so anticipated
# failures can be shown in the web UI.
try:
    # Read the metadata as UTF-8 text and parse it using json.loads(). The resulting dictionary
    # contains the dataset provenance and expected file checksum.
    metadata = json.loads(meta_path.read_text(encoding='utf-8'))
    # Validate provenance in three parts: source_url must equal the specified Kaggle URL;
    # permission_confirmed must be the JSON Boolean true (not merely a truthy string); and every
    # listed metadata field must be truthy. The generator expression checks each key using
    # dict.get(), which returns None for absent keys. any() is True if at least one required field
    # is absent or empty. The or operators mean any failed condition triggers the next line. This
    # checks completeness, not the independent truth of the metadata.
    if metadata.get('source_url') != 'https://www.kaggle.com/datasets/willianoliveiragibin/healthcare-insurance' or metadata.get('permission_confirmed') is not True or any(not metadata.get(k) for k in ['original_filename','download_date','description','license_or_permission','currency_or_units','coverage']):
        # Raise a ValueError with an actionable message when the provenance checks fail. Control
        # transfers directly to the matching except block below.
        raise ValueError('Complete verified source metadata and confirm permission first.')
    # Compare the expected SHA-256 checksum stored in metadata with the actual checksum of the
    # cleaned CSV bytes. Even a line-ending change can alter the hash.
    if metadata.get('cleaned_sha256') != digest(CLEAN):
        # Reject a mismatched file rather than silently displaying potentially stale or altered
        # results. Regenerate and deploy the matching CSV and metadata together.
        raise ValueError('Cleaned CSV hash does not match the notebook output; rerun the notebook.')
    # Convert the Path to a string and obtain its modification time in nanoseconds via stat(). Pass
    # both into the cached loader. df is the validated full DataFrame used by the dashboard.
    df = prepare(str(CLEAN), CLEAN.stat().st_mtime_ns)
# Catch anticipated ValueError (including malformed JSON), OSError (file access problems) or
# AssertionError (failed validation). as exc binds the exception object so its message can be
# displayed. Unexpected programming errors are not swallowed.
except (ValueError, OSError, AssertionError) as exc:
    # Convert the exception to text and display it using st.error(); then stop execution. The
    # semicolon separates two independent Python statements on one line.
    st.error(str(exc)); st.stop()
# Retrieve the recorded currency or units from the metadata dictionary. Use this rather than
# assuming all insurance charges are denominated in a particular currency.
unit = metadata['currency_or_units']
# Add a heading to the sidebar to group the interactive filtering controls.
st.sidebar.header('Filter records')
# Create an age-band multiselect. The list comprehension iterates through BANDS in the intended
# order and keeps only labels present in df.age_band (converted to a set for membership testing).
# The same list is supplied as default so all available bands start selected. ages is the list of
# currently selected labels.
ages = st.sidebar.multiselect('Age bands', [b for b in BANDS if b in set(df.age_band)], default=[b for b in BANDS if b in set(df.age_band)])
# Create a smoking-status multiselect. unique() extracts distinct values from the smoker Series;
# sorted() provides predictable display order. All available values are selected initially, and
# smokers holds the current selections.
smokers = st.sidebar.multiselect('Smoking status', sorted(df.smoker.unique()), default=sorted(df.smoker.unique()))
# Create the region multiselect using the same unique-value and sorting approach. regions contains
# the selected categories, not geographic coordinates.
regions = st.sidebar.multiselect('Region', sorted(df.region.unique()), default=sorted(df.region.unique()))
# Call the shared filter_data function to apply the three selection lists to the full dataset. view
# contains the matching subset; downstream metrics and charts use it rather than df.
view = filter_data(df, ages, smokers, regions)
# Display the number of selected records relative to the full validated dataset and show units. The
# f-string inserts Python expressions; :, formats counts with thousands separators.
st.caption(f'{len(view):,} of {len(df):,} validated records • Units: {unit}')
# Check the DataFrame empty property before computing statistics. An empty selection cannot support
# meaningful averages or charts.
if view.empty:
    # Show a warning explaining how to recover from an empty filter selection, then stop the current
    # run. Changing a widget triggers a fresh run, so the dashboard can recover without restarting
    # the server.
    st.warning('No records match these filters. Select at least one value in each control.'); st.stop()
# Create four equal-width Streamlit layout columns and store their container objects in cols. Python
# indexes this list starting at zero.
cols = st.columns(4)
# Display the selected record count in the first metric card, formatted with thousands separators.
cols[0].metric('Records', f'{len(view):,}')
# Compute the arithmetic mean of the selected charges Series and display it in the second card.
# :,.2f formats the value with commas and exactly two decimal places; formatting does not change the
# calculation.
cols[1].metric('Mean charges', f'{view.charges.mean():,.2f}')
# Compute the median (50th percentile) of selected charges and show it in the third card. The median
# is less sensitive than the mean to very high charges.
cols[2].metric('Median charges', f'{view.charges.median():,.2f}')
# Use Series.eq("yes") to create True/False values indicating smokers. Their mean is the fraction of
# selected records that are smokers (True=1, False=0). :.1% multiplies the displayed fraction by 100
# and adds a percent sign with one decimal place.
cols[3].metric('Smoker share', f'{view.smoker.eq("yes").mean():.1%}')
# Create an expandable container for the management summary. with directs Streamlit elements inside
# the indented block into this container; expanded=True makes it open initially.
with st.expander('Management summary', expanded=True):
    # Generate the management narrative using the current filtered DataFrame and recorded units.
    # st.markdown renders its text. This is a reusable calculation-based narrative, not a live AI
    # API call.
    st.markdown(narrative(view, unit))
# Create four tab containers and store them in a list in the order shown. Tabs organize related
# findings; ordinary Streamlit tabs do not by themselves prevent hidden-tab code from executing.
tabs = st.tabs(['Overview & smoking', 'Age & BMI', 'Regional analysis', 'Methods & limitations'])

# Define a chart-display helper that accepts a chart type name. This avoids repeating figure
# creation, rendering and cleanup code for each tab. It uses the current view and unit from the
# enclosing module scope.
def show(kind):
    # Call the shared chart function with the selected data, requested chart type and units. It
    # returns a Matplotlib Figure object, assigned to fig.
    fig = chart(view, kind, unit)
    # Render the figure in Streamlit and close it via pyplot to release Matplotlib’s figure
    # resources. This matters because widget interactions cause repeated script execution. The
    # semicolon separates two statements.
    st.pyplot(fig); plt.close(fig)

# Enter the first tab container (index 0) so the following UI elements appear under Overview &
# smoking.
with tabs[0]:
    # Create two side-by-side column containers. Tuple unpacking assigns the first to left and the
    # second to right.
    left, right = st.columns(2)
    # Within the left column, call show with the histogram chart key to display the distribution of
    # selected insurance charges and reveal possible skew.
    with left: show('histogram')
    # Within the right column, display the smoking-status box plot to compare medians, spread and
    # unusual observations across smoking groups.
    with right: show('smoking')
    # Calculate grouped charge statistics by smoker using the shared summary function and display
    # the result as an interactive table. hide_index=True suppresses the redundant DataFrame row
    # index.
    st.dataframe(summary(view, 'smoker'), hide_index=True)
    # Add a plain-language interpretation: mean is useful for average expense planning; median
    # represents the middle record; points beyond boxplot whiskers are not proof of data errors.
    st.caption('Mean reflects total expense per record; median describes a typical record. Boxplot points are not automatically errors.')
# Enter the second tab container, dedicated to age and BMI relationships.
with tabs[1]:
    # Create two columns to present related scatter plots side by side for comparison.
    left, right = st.columns(2)
    # Display the age-versus-charges scatter plot in the left column using the chart key age.
    with left: show('age')
    # Display the BMI-versus-charges scatter plot in the right column using the chart key bmi.
    with right: show('bmi')
    # Call the shared correlations function on the filtered data and render its results as a table.
    # This provides numerical association measures alongside the plots; suppress the default row
    # index.
    st.dataframe(correlations(view), hide_index=True)
    # Render the numeric correlation heatmap to help readers compare linear relationships visually.
    show('heatmap')
    # Explain Pearson correlation and why examining smoking groups separately can be informative.
    # Constant variables or insufficient observations can make correlation undefined; correlation
    # does not establish causation.
    st.caption('Pearson r measures linear association. Smoking-stratified values help expose different patterns; small or constant groups can produce undefined r.')
# Enter the third tab container for regional comparisons.
with tabs[2]:
    # Display the region chart, then show the corresponding regional descriptive statistics. Both
    # use the selected data. The semicolon separates the chart call from the table call.
    show('region'); st.dataframe(summary(view, 'region'), hide_index=True)
    # Display the smoking-stratified regional chart and group the table by both region and smoker.
    # Comparing within smoking groups helps investigate whether overall regional differences reflect
    # different smoking-group composition.
    show('stratified'); st.dataframe(summary(view, ['region','smoker']), hide_index=True)
    # Explain the geographic limitation: region labels are broad categories, not precise locations.
    # Differences in smoking-group composition may affect aggregate means.
    st.caption('Region labels are categories, not coordinates. Smoking composition can influence overall regional means.')
# Enter the fourth tab container to explain methodology, provenance and limitations.
with tabs[3]:
    # Render the documented methodological choices and inference limits: secondary data, no unique
    # ID, retained valid repeated records and high charges, quarantined invalid rows, no imputation,
    # and no causal or individual pricing conclusions.
    st.markdown('Data are secondary, with no unique person identifier. Matching valid rows and valid high charges are retained. Invalid records are quarantined; no imputation is used. No causal, temporal or individual pricing inference is supported.')
    # Display the verified source URL and recorded coverage from metadata using st.write. The
    # semicolon separates two separate UI calls.
    st.write('Source:', metadata['source_url']); st.write('Coverage:', metadata['coverage'])
    # Acknowledge ChatGPT assistance and distinguish generated wording from numerical values
    # computed using the current data selection. This supports transparent AI attribution.
    st.write('AI assistance: ChatGPT contributed to code and narrative wording; numerical statements are computed from the selection.')
