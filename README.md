# FLO Customer Segmentation

An end-to-end customer analytics project that segments FLO's omnichannel shoppers using RFM-style behavioral features, K-Means and hierarchical clustering. The analysis translates recency, frequency, monetary value, tenure and online/offline purchasing mix into actionable customer groups for retention and campaign planning.

## Dataset

`flo_data_20k.csv` contains 19,945 customers and 12 variables. It represents the historical purchasing behavior of customers who shopped both online and offline (omnichannel) during 2020–2021.

## Approach

The following features were derived from the raw data: recency, frequency, monetary value, tenure, and `omni_ratio`. These features were standardized using `StandardScaler` before applying two clustering methods.

**K-Means:** The number of clusters was set to `k=6` based on the Elbow and Silhouette plots. The resulting clusters were named by examining their centroid profiles.

**Hierarchical Clustering:** The Ward linkage method is used for the dendrogram and `AgglomerativeClustering`, both on the same fixed sample of up to 2,000 customers. Hierarchical clustering is not run on all 20,000 rows because its O(n²) time and memory requirements make that impractical.

Silhouette scores for K-Means and hierarchical clustering are calculated on the same sample. The results are regenerated when the code is run and should not be directly compared with scores produced using a different sample or scaling procedure.

## Segment Profiles and Business Interpretation

| Segment | Customer Count | Average Spending |
|---|---:|---:|
| Champions | 9 | ~₺25,000 |
| Loyal Customers | 762 | ~₺3,000 |
| Potentially Loyal | 5,309 | ~₺886 |
| At Risk | 6,987 | ~₺534 |
| Hibernating | 1,967 | ~₺807 |
| New Customers | 4,911 | ~₺490 |

## Installation

```bash
pip install pandas numpy matplotlib scikit-learn scipy
python flo_segmentation.py
```

The `outputs/` directory is created automatically by the script.

## Generated Outputs

```
outputs/
├── 01_kmeans_optimal_k.png       # Elbow and Silhouette plots
├── 02_kmeans_radar.png           # K-Means segment profiles
├── 03_kmeans_bars.png            # Segment size and spending comparison
├── 04_dendrogram.png             # Ward dendrogram
├── 05_hc_radar.png               # Hierarchical-clustering segment profiles
├── flo_customer_segments.csv     # Customer-level segment labels
└── kmeans_segment_summary.csv    # Segment-level statistics
```

## Data and Calculation Notes

- `omni_ratio` is set to zero when the total number of orders is zero, preventing division by zero.
- Hierarchical clustering is fitted only on the fixed sample of up to 2,000 customers. In the CSV output, `hc_label` is empty for customers outside this sample.
- The Silhouette comparison uses the same sample for both clustering methods.

## Observations

- The Champions segment contains only 9 customers. Although this may look like an outlier group, its spending profile is sufficiently different to justify keeping it separate.
- The At Risk segment is the largest group (more than 7,000 customers), making it a potential priority for targeted retention campaigns.
- The `omni_ratio` feature was added to capture the balance between online and offline shopping; it reveals meaningful differences between segments.
