# Quantitative Mapping of the Distal Radius to Aid Screw Selection for Volar Plate Fixation and Single-use Distal Radius Kits

C.L.E. Laane\*, J.S. Pratap\*, R.C. Cross, O.Y.J. Shen, M.M.E. Wijffels, N.C. Chen, A.R. Bhashyam (\*equal contribution)

*Journal of the American Academy of Orthopaedic Surgeons*. [10.5435/JAAOS-D-25-00250](https://doi.org/10.5435/JAAOS-D-25-00250)

<img src="figure.png" width="100%" alt="Outlines of segmented slices, and the thickness map made from them">

<sub>Synthetic example.</sub>

Maps the thickness of the distal radius from segmented CT slices, averages the maps across patients, and relates thickness to patient characteristics.

## Running

    pip install -r requirements.txt
    python make_example.py    # writes a small synthetic data set

1. `thickness_mapping.ipynb`: one map per scan, then the average map
2. `thickness_metadata_analysis.ipynb`: subgroup maps and mixed-effects models

To use your own scans, replace the example files:

- `masks/<scan>/<scan>_<slice>.png`: segmented slices
- `axials/<scan>_<slice>.png`: matching CT slices
- `heatmaps_raw/<scan>.png`: maps from the first notebook (uncomment its save lines)
- `res/dicom_parameters.csv`, `res/metadata.csv`: `side_of_ct` 1 = left; `sex` 1 = female, 2 = male

## Data

Patient scans and records are not shared.

## License

MIT. If you use this code, please cite the paper.
