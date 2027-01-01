# Schemes by construction

[Browse by dimension](README.md) · [CSV](results.csv) · [Archive](../archive/README.md) · [How the schemes are found](../README.md#how-the-schemes-are-found)

Each format appears once. Products count ordered bilinear multiplications. See [coefficient classes](../README.md#coefficient-conventions) and [balancing](../construction/balanced/README.md).

[Rectangular cyclic windows](#rectangular-cyclic-windows) · [Cyclic windows](#cyclic-windows) · [Output directions and aggregation](#output-directions-and-aggregation) · [Paired blocks](#paired-blocks) · [Four-edge cycle](#four-edge-cycle) · [Shared directions](#shared-directions) · [LITA restrictions and sums](#lita-restrictions-and-sums) · [Block reductions and refinements](#block-reductions-and-refinements) · [Triangles](#triangles) · [Interpolation](#interpolation) · [Interpolation and aligned blocks](#interpolation-and-aligned-blocks) · [Six shared pairs](#six-shared-pairs) · [Cyclic schemes](#cyclic-schemes) · [Two periods and paired cuts](#two-periods-and-paired-cuts) · [The 80-product grid](#the-80-product-grid) · [Pair elimination](#pair-elimination) · [Projections and elimination](#projections-and-elimination) · [Sums and corner blocks](#sums-and-corner-blocks) · [Grouped 2x3x4 products](#grouped-2x3x4-products) · [Grouped grid blocks](#grouped-grid-blocks) · [Practical grid blocks](#practical-grid-blocks) · [XOR grid and sums](#xor-grid-and-sums) · [Latin cube](#latin-cube) · [Projected grids](#projected-grids) · [Projections by edge partitions](#projections-by-edge-partitions) · [Grid quotients and restrictions](#grid-quotients-and-restrictions) · [Sums from grid quotients](#sums-from-grid-quotients) · [Strassen on blocks](#strassen-on-blocks) · [Grouping and substitution](#grouping-and-substitution) · [Axis splits and tensor products](#axis-splits-and-tensor-products) · [Shortened blocks](#shortened-blocks) · [Unequal blocks](#unequal-blocks) · [Folded blocks and subspaces](#folded-blocks-and-subspaces) · [Grouped products](#grouped-products) · [Block sums](#block-sums) · [Linear elimination](#linear-elimination)

## Rectangular cyclic windows

[Construction notes](../construction/rectangular_windows/README.md)

| Format | Products | Class | Method | Coefficients |
|---|---:|---|---|---|
| ⟨3,5,12⟩ | **132** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x5x12_m132_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x5x12_132.txt.gz) · [Maple](maple/rectangular_windows/3x5x12_rank132_tensor.mpl.gz) |
| ⟨3,5,14⟩ | **154** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x5x14_m154_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x5x14_154.txt.gz) · [Maple](maple/rectangular_windows/3x5x14_rank154_tensor.mpl.gz) |
| ⟨3,5,16⟩ | **176** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x5x16_m176_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x5x16_176.txt.gz) · [Maple](maple/rectangular_windows/3x5x16_rank176_tensor.mpl.gz) |
| ⟨3,5,18⟩ | **198** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x5x18_m198_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x5x18_198.txt.gz) · [Maple](maple/rectangular_windows/3x5x18_rank198_tensor.mpl.gz) |
| ⟨3,5,20⟩ | **220** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x5x20_m220_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x5x20_220.txt.gz) · [Maple](maple/rectangular_windows/3x5x20_rank220_tensor.mpl.gz) |
| ⟨3,5,22⟩ | **242** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x5x22_m242_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x5x22_242.txt.gz) · [Maple](maple/rectangular_windows/3x5x22_rank242_tensor.mpl.gz) |
| ⟨3,5,26⟩ | **286** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x5x26_m286_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x5x26_286.txt.gz) · [Maple](maple/rectangular_windows/3x5x26_rank286_tensor.mpl.gz) |
| ⟨3,5,28⟩ | **308** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x5x28_m308_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x5x28_308.txt.gz) · [Maple](maple/rectangular_windows/3x5x28_rank308_tensor.mpl.gz) |
| ⟨3,5,32⟩ | **352** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x5x32_m352_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x5x32_352.txt.gz) · [Maple](maple/rectangular_windows/3x5x32_rank352_tensor.mpl.gz) |
| ⟨3,6,14⟩ | **182** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x6x14_m182_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x6x14_182.txt.gz) · [Maple](maple/rectangular_windows/3x6x14_rank182_tensor.mpl.gz) |
| ⟨3,6,15⟩ | **199** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/3x6x15_m199_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x6x15_199.txt.gz) · [Maple](maple/rectangular_windows/3x6x15_rank199_tensor.mpl.gz) |
| ⟨3,6,16⟩ | **208** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x6x16_m208_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x6x16_208.txt.gz) · [Maple](maple/rectangular_windows/3x6x16_rank208_tensor.mpl.gz) |
| ⟨3,6,18⟩ | **234** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x6x18_m234_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x6x18_234.txt.gz) · [Maple](maple/rectangular_windows/3x6x18_rank234_tensor.mpl.gz) |
| ⟨3,6,20⟩ | **260** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x6x20_m260_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x6x20_260.txt.gz) · [Maple](maple/rectangular_windows/3x6x20_rank260_tensor.mpl.gz) |
| ⟨3,6,22⟩ | **286** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x6x22_m286_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x6x22_286.txt.gz) · [Maple](maple/rectangular_windows/3x6x22_rank286_tensor.mpl.gz) |
| ⟨3,6,24⟩ | **312** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x6x24_m312_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x6x24_312.txt.gz) · [Maple](maple/rectangular_windows/3x6x24_rank312_tensor.mpl.gz) |
| ⟨3,6,26⟩ | **338** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x6x26_m338_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x6x26_338.txt.gz) · [Maple](maple/rectangular_windows/3x6x26_rank338_tensor.mpl.gz) |
| ⟨3,6,28⟩ | **364** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x6x28_m364_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x6x28_364.txt.gz) · [Maple](maple/rectangular_windows/3x6x28_rank364_tensor.mpl.gz) |
| ⟨3,6,30⟩ | **390** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x6x30_m390_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x6x30_390.txt.gz) · [Maple](maple/rectangular_windows/3x6x30_rank390_tensor.mpl.gz) |
| ⟨3,6,32⟩ | **416** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x6x32_m416_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x6x32_416.txt.gz) · [Maple](maple/rectangular_windows/3x6x32_rank416_tensor.mpl.gz) |
| ⟨3,7,17⟩ | **258** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/3x7x17_m258_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x7x17_258.txt.gz) · [Maple](maple/rectangular_windows/3x7x17_rank258_tensor.mpl.gz) |
| ⟨3,7,18⟩ | **270** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x7x18_m270_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x7x18_270.txt.gz) · [Maple](maple/rectangular_windows/3x7x18_rank270_tensor.mpl.gz) |
| ⟨3,7,19⟩ | **288** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/3x7x19_m288_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x7x19_288.txt.gz) · [Maple](maple/rectangular_windows/3x7x19_rank288_tensor.mpl.gz) |
| ⟨3,7,20⟩ | **300** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x7x20_m300_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x7x20_300.txt.gz) · [Maple](maple/rectangular_windows/3x7x20_rank300_tensor.mpl.gz) |
| ⟨3,7,21⟩ | **318** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/3x7x21_m318_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x7x21_318.txt.gz) · [Maple](maple/rectangular_windows/3x7x21_rank318_tensor.mpl.gz) |
| ⟨3,7,22⟩ | **330** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x7x22_m330_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x7x22_330.txt.gz) · [Maple](maple/rectangular_windows/3x7x22_rank330_tensor.mpl.gz) |
| ⟨3,7,23⟩ | **348** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/3x7x23_m348_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x7x23_348.txt.gz) · [Maple](maple/rectangular_windows/3x7x23_rank348_tensor.mpl.gz) |
| ⟨3,7,24⟩ | **360** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x7x24_m360_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x7x24_360.txt.gz) · [Maple](maple/rectangular_windows/3x7x24_rank360_tensor.mpl.gz) |
| ⟨3,7,25⟩ | **378** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/3x7x25_m378_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x7x25_378.txt.gz) · [Maple](maple/rectangular_windows/3x7x25_rank378_tensor.mpl.gz) |
| ⟨3,7,26⟩ | **390** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x7x26_m390_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x7x26_390.txt.gz) · [Maple](maple/rectangular_windows/3x7x26_rank390_tensor.mpl.gz) |
| ⟨3,7,27⟩ | **408** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/3x7x27_m408_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x7x27_408.txt.gz) · [Maple](maple/rectangular_windows/3x7x27_rank408_tensor.mpl.gz) |
| ⟨3,7,29⟩ | **438** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/3x7x29_m438_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x7x29_438.txt.gz) · [Maple](maple/rectangular_windows/3x7x29_rank438_tensor.mpl.gz) |
| ⟨3,7,30⟩ | **450** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x7x30_m450_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x7x30_450.txt.gz) · [Maple](maple/rectangular_windows/3x7x30_rank450_tensor.mpl.gz) |
| ⟨3,7,31⟩ | **468** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/3x7x31_m468_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x7x31_468.txt.gz) · [Maple](maple/rectangular_windows/3x7x31_rank468_tensor.mpl.gz) |
| ⟨3,8,18⟩ | **306** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x8x18_m306_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x8x18_306.txt.gz) · [Maple](maple/rectangular_windows/3x8x18_rank306_tensor.mpl.gz) |
| ⟨3,8,26⟩ | **442** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x8x26_m442_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x8x26_442.txt.gz) · [Maple](maple/rectangular_windows/3x8x26_rank442_tensor.mpl.gz) |
| ⟨3,8,28⟩ | **476** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x8x28_m476_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x8x28_476.txt.gz) · [Maple](maple/rectangular_windows/3x8x28_rank476_tensor.mpl.gz) |
| ⟨3,8,30⟩ | **510** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x8x30_m510_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x8x30_510.txt.gz) · [Maple](maple/rectangular_windows/3x8x30_rank510_tensor.mpl.gz) |
| ⟨3,8,31⟩ | **531** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/3x8x31_m531_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x8x31_531.txt.gz) · [Maple](maple/rectangular_windows/3x8x31_rank531_tensor.mpl.gz) |
| ⟨3,8,32⟩ | **544** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x8x32_m544_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x8x32_544.txt.gz) · [Maple](maple/rectangular_windows/3x8x32_rank544_tensor.mpl.gz) |
| ⟨3,9,20⟩ | **380** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x9x20_m380_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x9x20_380.txt.gz) · [Maple](maple/rectangular_windows/3x9x20_rank380_tensor.mpl.gz) |
| ⟨3,9,21⟩ | **404** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/3x9x21_m404_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x9x21_404.txt.gz) · [Maple](maple/rectangular_windows/3x9x21_rank404_tensor.mpl.gz) |
| ⟨3,9,22⟩ | **418** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x9x22_m418_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x9x22_418.txt.gz) · [Maple](maple/rectangular_windows/3x9x22_rank418_tensor.mpl.gz) |
| ⟨3,9,23⟩ | **442** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/3x9x23_m442_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x9x23_442.txt.gz) · [Maple](maple/rectangular_windows/3x9x23_rank442_tensor.mpl.gz) |
| ⟨3,9,24⟩ | **456** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x9x24_m456_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x9x24_456.txt.gz) · [Maple](maple/rectangular_windows/3x9x24_rank456_tensor.mpl.gz) |
| ⟨3,9,25⟩ | **480** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/3x9x25_m480_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x9x25_480.txt.gz) · [Maple](maple/rectangular_windows/3x9x25_rank480_tensor.mpl.gz) |
| ⟨3,9,26⟩ | **494** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x9x26_m494_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x9x26_494.txt.gz) · [Maple](maple/rectangular_windows/3x9x26_rank494_tensor.mpl.gz) |
| ⟨3,9,27⟩ | **518** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/3x9x27_m518_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x9x27_518.txt.gz) · [Maple](maple/rectangular_windows/3x9x27_rank518_tensor.mpl.gz) |
| ⟨3,9,28⟩ | **532** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x9x28_m532_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x9x28_532.txt.gz) · [Maple](maple/rectangular_windows/3x9x28_rank532_tensor.mpl.gz) |
| ⟨3,9,29⟩ | **556** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/3x9x29_m556_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x9x29_556.txt.gz) · [Maple](maple/rectangular_windows/3x9x29_rank556_tensor.mpl.gz) |
| ⟨3,9,30⟩ | **570** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x9x30_m570_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x9x30_570.txt.gz) · [Maple](maple/rectangular_windows/3x9x30_rank570_tensor.mpl.gz) |
| ⟨3,9,31⟩ | **594** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/3x9x31_m594_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x9x31_594.txt.gz) · [Maple](maple/rectangular_windows/3x9x31_rank594_tensor.mpl.gz) |
| ⟨3,9,32⟩ | **608** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x9x32_m608_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x9x32_608.txt.gz) · [Maple](maple/rectangular_windows/3x9x32_rank608_tensor.mpl.gz) |
| ⟨3,10,22⟩ | **462** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x10x22_m462_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x10x22_462.txt.gz) · [Maple](maple/rectangular_windows/3x10x22_rank462_tensor.mpl.gz) |
| ⟨3,10,23⟩ | **489** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/3x10x23_m489_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x10x23_489.txt.gz) · [Maple](maple/rectangular_windows/3x10x23_rank489_tensor.mpl.gz) |
| ⟨3,10,24⟩ | **504** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x10x24_m504_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x10x24_504.txt.gz) · [Maple](maple/rectangular_windows/3x10x24_rank504_tensor.mpl.gz) |
| ⟨3,10,25⟩ | **531** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/3x10x25_m531_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x10x25_531.txt.gz) · [Maple](maple/rectangular_windows/3x10x25_rank531_tensor.mpl.gz) |
| ⟨3,10,26⟩ | **546** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x10x26_m546_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x10x26_546.txt.gz) · [Maple](maple/rectangular_windows/3x10x26_rank546_tensor.mpl.gz) |
| ⟨3,10,27⟩ | **573** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/3x10x27_m573_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x10x27_573.txt.gz) · [Maple](maple/rectangular_windows/3x10x27_rank573_tensor.mpl.gz) |
| ⟨3,10,28⟩ | **588** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x10x28_m588_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x10x28_588.txt.gz) · [Maple](maple/rectangular_windows/3x10x28_rank588_tensor.mpl.gz) |
| ⟨3,10,29⟩ | **615** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/3x10x29_m615_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x10x29_615.txt.gz) · [Maple](maple/rectangular_windows/3x10x29_rank615_tensor.mpl.gz) |
| ⟨3,10,30⟩ | **630** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x10x30_m630_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x10x30_630.txt.gz) · [Maple](maple/rectangular_windows/3x10x30_rank630_tensor.mpl.gz) |
| ⟨3,10,31⟩ | **657** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/3x10x31_m657_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x10x31_657.txt.gz) · [Maple](maple/rectangular_windows/3x10x31_rank657_tensor.mpl.gz) |
| ⟨3,10,32⟩ | **672** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x10x32_m672_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x10x32_672.txt.gz) · [Maple](maple/rectangular_windows/3x10x32_rank672_tensor.mpl.gz) |
| ⟨3,11,25⟩ | **582** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/3x11x25_m582_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x11x25_582.txt.gz) · [Maple](maple/rectangular_windows/3x11x25_rank582_tensor.mpl.gz) |
| ⟨3,11,26⟩ | **598** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x11x26_m598_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x11x26_598.txt.gz) · [Maple](maple/rectangular_windows/3x11x26_rank598_tensor.mpl.gz) |
| ⟨3,11,28⟩ | **644** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x11x28_m644_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x11x28_644.txt.gz) · [Maple](maple/rectangular_windows/3x11x28_rank644_tensor.mpl.gz) |
| ⟨3,11,29⟩ | **674** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/3x11x29_m674_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x11x29_674.txt.gz) · [Maple](maple/rectangular_windows/3x11x29_rank674_tensor.mpl.gz) |
| ⟨3,11,30⟩ | **690** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x11x30_m690_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x11x30_690.txt.gz) · [Maple](maple/rectangular_windows/3x11x30_rank690_tensor.mpl.gz) |
| ⟨3,11,31⟩ | **720** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/3x11x31_m720_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x11x31_720.txt.gz) · [Maple](maple/rectangular_windows/3x11x31_rank720_tensor.mpl.gz) |
| ⟨3,11,32⟩ | **736** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x11x32_m736_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x11x32_736.txt.gz) · [Maple](maple/rectangular_windows/3x11x32_rank736_tensor.mpl.gz) |
| ⟨3,12,26⟩ | **650** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x12x26_m650_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x12x26_650.txt.gz) · [Maple](maple/rectangular_windows/3x12x26_rank650_tensor.mpl.gz) |
| ⟨3,12,27⟩ | **683** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/3x12x27_m683_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x12x27_683.txt.gz) · [Maple](maple/rectangular_windows/3x12x27_rank683_tensor.mpl.gz) |
| ⟨3,12,28⟩ | **700** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x12x28_m700_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x12x28_700.txt.gz) · [Maple](maple/rectangular_windows/3x12x28_rank700_tensor.mpl.gz) |
| ⟨3,12,30⟩ | **750** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x12x30_m750_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x12x30_750.txt.gz) · [Maple](maple/rectangular_windows/3x12x30_rank750_tensor.mpl.gz) |
| ⟨3,12,32⟩ | **800** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x12x32_m800_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x12x32_800.txt.gz) · [Maple](maple/rectangular_windows/3x12x32_rank800_tensor.mpl.gz) |
| ⟨3,13,28⟩ | **756** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x13x28_m756_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x13x28_756.txt.gz) · [Maple](maple/rectangular_windows/3x13x28_rank756_tensor.mpl.gz) |
| ⟨3,13,29⟩ | **792** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/3x13x29_m792_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x13x29_792.txt.gz) · [Maple](maple/rectangular_windows/3x13x29_rank792_tensor.mpl.gz) |
| ⟨3,13,30⟩ | **810** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x13x30_m810_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x13x30_810.txt.gz) · [Maple](maple/rectangular_windows/3x13x30_rank810_tensor.mpl.gz) |
| ⟨3,13,32⟩ | **864** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x13x32_m864_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x13x32_864.txt.gz) · [Maple](maple/rectangular_windows/3x13x32_rank864_tensor.mpl.gz) |
| ⟨3,14,30⟩ | **870** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x14x30_m870_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x14x30_870.txt.gz) · [Maple](maple/rectangular_windows/3x14x30_rank870_tensor.mpl.gz) |
| ⟨3,14,31⟩ | **909** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/3x14x31_m909_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x14x31_909.txt.gz) · [Maple](maple/rectangular_windows/3x14x31_rank909_tensor.mpl.gz) |
| ⟨3,14,32⟩ | **928** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/3x14x32_m928_Q.json.gz) · [TXT](../schemes/rectangular_windows/3x14x32_928.txt.gz) · [Maple](maple/rectangular_windows/3x14x32_rank928_tensor.mpl.gz) |
| ⟨4,4,12⟩ | **138** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x4x12_m138_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x4x12_138.txt.gz) · [Maple](maple/rectangular_windows/4x4x12_rank138_tensor.mpl.gz) |
| ⟨4,4,14⟩ | **161** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x4x14_m161_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x4x14_161.txt.gz) · [Maple](maple/rectangular_windows/4x4x14_rank161_tensor.mpl.gz) |
| ⟨4,4,18⟩ | **207** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x4x18_m207_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x4x18_207.txt.gz) · [Maple](maple/rectangular_windows/4x4x18_rank207_tensor.mpl.gz) |
| ⟨4,4,22⟩ | **253** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x4x22_m253_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x4x22_253.txt.gz) · [Maple](maple/rectangular_windows/4x4x22_rank253_tensor.mpl.gz) |
| ⟨4,4,24⟩ | **276** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x4x24_m276_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x4x24_276.txt.gz) · [Maple](maple/rectangular_windows/4x4x24_rank276_tensor.mpl.gz) |
| ⟨4,5,12⟩ | **168** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x5x12_m168_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x5x12_168.txt.gz) · [Maple](maple/rectangular_windows/4x5x12_rank168_tensor.mpl.gz) |
| ⟨4,5,13⟩ | **186** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/4x5x13_m186_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x5x13_186.txt.gz) · [Maple](maple/rectangular_windows/4x5x13_rank186_tensor.mpl.gz) |
| ⟨4,5,14⟩ | **196** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x5x14_m196_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x5x14_196.txt.gz) · [Maple](maple/rectangular_windows/4x5x14_rank196_tensor.mpl.gz) |
| ⟨4,5,15⟩ | **214** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/4x5x15_m214_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x5x15_214.txt.gz) · [Maple](maple/rectangular_windows/4x5x15_rank214_tensor.mpl.gz) |
| ⟨4,5,16⟩ | **224** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x5x16_m224_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x5x16_224.txt.gz) · [Maple](maple/rectangular_windows/4x5x16_rank224_tensor.mpl.gz) |
| ⟨4,5,17⟩ | **242** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/4x5x17_m242_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x5x17_242.txt.gz) · [Maple](maple/rectangular_windows/4x5x17_rank242_tensor.mpl.gz) |
| ⟨4,5,18⟩ | **252** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x5x18_m252_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x5x18_252.txt.gz) · [Maple](maple/rectangular_windows/4x5x18_rank252_tensor.mpl.gz) |
| ⟨4,5,19⟩ | **270** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/4x5x19_m270_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x5x19_270.txt.gz) · [Maple](maple/rectangular_windows/4x5x19_rank270_tensor.mpl.gz) |
| ⟨4,5,20⟩ | **280** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x5x20_m280_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x5x20_280.txt.gz) · [Maple](maple/rectangular_windows/4x5x20_rank280_tensor.mpl.gz) |
| ⟨4,5,21⟩ | **298** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/4x5x21_m298_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x5x21_298.txt.gz) · [Maple](maple/rectangular_windows/4x5x21_rank298_tensor.mpl.gz) |
| ⟨4,5,22⟩ | **308** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x5x22_m308_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x5x22_308.txt.gz) · [Maple](maple/rectangular_windows/4x5x22_rank308_tensor.mpl.gz) |
| ⟨4,5,23⟩ | **326** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/4x5x23_m326_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x5x23_326.txt.gz) · [Maple](maple/rectangular_windows/4x5x23_rank326_tensor.mpl.gz) |
| ⟨4,5,24⟩ | **336** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x5x24_m336_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x5x24_336.txt.gz) · [Maple](maple/rectangular_windows/4x5x24_rank336_tensor.mpl.gz) |
| ⟨4,5,26⟩ | **364** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x5x26_m364_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x5x26_364.txt.gz) · [Maple](maple/rectangular_windows/4x5x26_rank364_tensor.mpl.gz) |
| ⟨4,5,28⟩ | **392** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x5x28_m392_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x5x28_392.txt.gz) · [Maple](maple/rectangular_windows/4x5x28_rank392_tensor.mpl.gz) |
| ⟨4,5,29⟩ | **410** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/4x5x29_m410_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x5x29_410.txt.gz) · [Maple](maple/rectangular_windows/4x5x29_rank410_tensor.mpl.gz) |
| ⟨4,5,30⟩ | **420** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x5x30_m420_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x5x30_420.txt.gz) · [Maple](maple/rectangular_windows/4x5x30_rank420_tensor.mpl.gz) |
| ⟨4,5,31⟩ | **438** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/4x5x31_m438_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x5x31_438.txt.gz) · [Maple](maple/rectangular_windows/4x5x31_rank438_tensor.mpl.gz) |
| ⟨4,5,32⟩ | **448** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x5x32_m448_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x5x32_448.txt.gz) · [Maple](maple/rectangular_windows/4x5x32_rank448_tensor.mpl.gz) |
| ⟨4,6,14⟩ | **231** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x6x14_m231_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x6x14_231.txt.gz) · [Maple](maple/rectangular_windows/4x6x14_rank231_tensor.mpl.gz) |
| ⟨4,6,15⟩ | **253** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/4x6x15_m253_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x6x15_253.txt.gz) · [Maple](maple/rectangular_windows/4x6x15_rank253_tensor.mpl.gz) |
| ⟨4,6,16⟩ | **264** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x6x16_m264_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x6x16_264.txt.gz) · [Maple](maple/rectangular_windows/4x6x16_rank264_tensor.mpl.gz) |
| ⟨4,6,18⟩ | **297** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x6x18_m297_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x6x18_297.txt.gz) · [Maple](maple/rectangular_windows/4x6x18_rank297_tensor.mpl.gz) |
| ⟨4,6,20⟩ | **330** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x6x20_m330_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x6x20_330.txt.gz) · [Maple](maple/rectangular_windows/4x6x20_rank330_tensor.mpl.gz) |
| ⟨4,6,22⟩ | **363** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x6x22_m363_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x6x22_363.txt.gz) · [Maple](maple/rectangular_windows/4x6x22_rank363_tensor.mpl.gz) |
| ⟨4,6,24⟩ | **396** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x6x24_m396_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x6x24_396.txt.gz) · [Maple](maple/rectangular_windows/4x6x24_rank396_tensor.mpl.gz) |
| ⟨4,6,26⟩ | **429** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x6x26_m429_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x6x26_429.txt.gz) · [Maple](maple/rectangular_windows/4x6x26_rank429_tensor.mpl.gz) |
| ⟨4,6,28⟩ | **462** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x6x28_m462_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x6x28_462.txt.gz) · [Maple](maple/rectangular_windows/4x6x28_rank462_tensor.mpl.gz) |
| ⟨4,6,30⟩ | **495** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x6x30_m495_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x6x30_495.txt.gz) · [Maple](maple/rectangular_windows/4x6x30_rank495_tensor.mpl.gz) |
| ⟨4,6,32⟩ | **528** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x6x32_m528_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x6x32_528.txt.gz) · [Maple](maple/rectangular_windows/4x6x32_rank528_tensor.mpl.gz) |
| ⟨4,7,16⟩ | **304** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x7x16_m304_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x7x16_304.txt.gz) · [Maple](maple/rectangular_windows/4x7x16_rank304_tensor.mpl.gz) |
| ⟨4,7,17⟩ | **328** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/4x7x17_m328_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x7x17_328.txt.gz) · [Maple](maple/rectangular_windows/4x7x17_rank328_tensor.mpl.gz) |
| ⟨4,7,18⟩ | **342** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x7x18_m342_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x7x18_342.txt.gz) · [Maple](maple/rectangular_windows/4x7x18_rank342_tensor.mpl.gz) |
| ⟨4,7,19⟩ | **366** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/4x7x19_m366_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x7x19_366.txt.gz) · [Maple](maple/rectangular_windows/4x7x19_rank366_tensor.mpl.gz) |
| ⟨4,7,20⟩ | **380** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x7x20_m380_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x7x20_380.txt.gz) · [Maple](maple/rectangular_windows/4x7x20_rank380_tensor.mpl.gz) |
| ⟨4,7,21⟩ | **404** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/4x7x21_m404_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x7x21_404.txt.gz) · [Maple](maple/rectangular_windows/4x7x21_rank404_tensor.mpl.gz) |
| ⟨4,7,22⟩ | **418** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x7x22_m418_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x7x22_418.txt.gz) · [Maple](maple/rectangular_windows/4x7x22_rank418_tensor.mpl.gz) |
| ⟨4,7,23⟩ | **442** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/4x7x23_m442_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x7x23_442.txt.gz) · [Maple](maple/rectangular_windows/4x7x23_rank442_tensor.mpl.gz) |
| ⟨4,7,24⟩ | **456** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x7x24_m456_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x7x24_456.txt.gz) · [Maple](maple/rectangular_windows/4x7x24_rank456_tensor.mpl.gz) |
| ⟨4,7,25⟩ | **480** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/4x7x25_m480_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x7x25_480.txt.gz) · [Maple](maple/rectangular_windows/4x7x25_rank480_tensor.mpl.gz) |
| ⟨4,7,26⟩ | **494** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x7x26_m494_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x7x26_494.txt.gz) · [Maple](maple/rectangular_windows/4x7x26_rank494_tensor.mpl.gz) |
| ⟨4,7,27⟩ | **518** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/4x7x27_m518_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x7x27_518.txt.gz) · [Maple](maple/rectangular_windows/4x7x27_rank518_tensor.mpl.gz) |
| ⟨4,7,28⟩ | **532** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x7x28_m532_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x7x28_532.txt.gz) · [Maple](maple/rectangular_windows/4x7x28_rank532_tensor.mpl.gz) |
| ⟨4,7,29⟩ | **556** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/4x7x29_m556_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x7x29_556.txt.gz) · [Maple](maple/rectangular_windows/4x7x29_rank556_tensor.mpl.gz) |
| ⟨4,7,30⟩ | **570** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x7x30_m570_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x7x30_570.txt.gz) · [Maple](maple/rectangular_windows/4x7x30_rank570_tensor.mpl.gz) |
| ⟨4,7,31⟩ | **594** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/4x7x31_m594_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x7x31_594.txt.gz) · [Maple](maple/rectangular_windows/4x7x31_rank594_tensor.mpl.gz) |
| ⟨4,7,32⟩ | **608** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x7x32_m608_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x7x32_608.txt.gz) · [Maple](maple/rectangular_windows/4x7x32_rank608_tensor.mpl.gz) |
| ⟨4,8,18⟩ | **387** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x8x18_m387_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x8x18_387.txt.gz) · [Maple](maple/rectangular_windows/4x8x18_rank387_tensor.mpl.gz) |
| ⟨4,8,19⟩ | **415** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/4x8x19_m415_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x8x19_415.txt.gz) · [Maple](maple/rectangular_windows/4x8x19_rank415_tensor.mpl.gz) |
| ⟨4,8,20⟩ | **430** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x8x20_m430_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x8x20_430.txt.gz) · [Maple](maple/rectangular_windows/4x8x20_rank430_tensor.mpl.gz) |
| ⟨4,8,21⟩ | **458** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/4x8x21_m458_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x8x21_458.txt.gz) · [Maple](maple/rectangular_windows/4x8x21_rank458_tensor.mpl.gz) |
| ⟨4,8,22⟩ | **473** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x8x22_m473_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x8x22_473.txt.gz) · [Maple](maple/rectangular_windows/4x8x22_rank473_tensor.mpl.gz) |
| ⟨4,8,23⟩ | **501** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/4x8x23_m501_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x8x23_501.txt.gz) · [Maple](maple/rectangular_windows/4x8x23_rank501_tensor.mpl.gz) |
| ⟨4,8,24⟩ | **516** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x8x24_m516_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x8x24_516.txt.gz) · [Maple](maple/rectangular_windows/4x8x24_rank516_tensor.mpl.gz) |
| ⟨4,8,25⟩ | **544** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/4x8x25_m544_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x8x25_544.txt.gz) · [Maple](maple/rectangular_windows/4x8x25_rank544_tensor.mpl.gz) |
| ⟨4,8,26⟩ | **559** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x8x26_m559_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x8x26_559.txt.gz) · [Maple](maple/rectangular_windows/4x8x26_rank559_tensor.mpl.gz) |
| ⟨4,8,27⟩ | **587** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/4x8x27_m587_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x8x27_587.txt.gz) · [Maple](maple/rectangular_windows/4x8x27_rank587_tensor.mpl.gz) |
| ⟨4,8,28⟩ | **602** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x8x28_m602_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x8x28_602.txt.gz) · [Maple](maple/rectangular_windows/4x8x28_rank602_tensor.mpl.gz) |
| ⟨4,8,29⟩ | **630** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/4x8x29_m630_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x8x29_630.txt.gz) · [Maple](maple/rectangular_windows/4x8x29_rank630_tensor.mpl.gz) |
| ⟨4,8,30⟩ | **645** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x8x30_m645_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x8x30_645.txt.gz) · [Maple](maple/rectangular_windows/4x8x30_rank645_tensor.mpl.gz) |
| ⟨4,8,31⟩ | **673** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/4x8x31_m673_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x8x31_673.txt.gz) · [Maple](maple/rectangular_windows/4x8x31_rank673_tensor.mpl.gz) |
| ⟨4,8,32⟩ | **688** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x8x32_m688_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x8x32_688.txt.gz) · [Maple](maple/rectangular_windows/4x8x32_rank688_tensor.mpl.gz) |
| ⟨4,9,21⟩ | **510** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/4x9x21_m510_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x9x21_510.txt.gz) · [Maple](maple/rectangular_windows/4x9x21_rank510_tensor.mpl.gz) |
| ⟨4,9,22⟩ | **528** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x9x22_m528_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x9x22_528.txt.gz) · [Maple](maple/rectangular_windows/4x9x22_rank528_tensor.mpl.gz) |
| ⟨4,9,23⟩ | **558** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/4x9x23_m558_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x9x23_558.txt.gz) · [Maple](maple/rectangular_windows/4x9x23_rank558_tensor.mpl.gz) |
| ⟨4,9,24⟩ | **576** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x9x24_m576_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x9x24_576.txt.gz) · [Maple](maple/rectangular_windows/4x9x24_rank576_tensor.mpl.gz) |
| ⟨4,9,25⟩ | **606** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/4x9x25_m606_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x9x25_606.txt.gz) · [Maple](maple/rectangular_windows/4x9x25_rank606_tensor.mpl.gz) |
| ⟨4,9,26⟩ | **624** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x9x26_m624_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x9x26_624.txt.gz) · [Maple](maple/rectangular_windows/4x9x26_rank624_tensor.mpl.gz) |
| ⟨4,9,27⟩ | **654** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/4x9x27_m654_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x9x27_654.txt.gz) · [Maple](maple/rectangular_windows/4x9x27_rank654_tensor.mpl.gz) |
| ⟨4,9,28⟩ | **672** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x9x28_m672_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x9x28_672.txt.gz) · [Maple](maple/rectangular_windows/4x9x28_rank672_tensor.mpl.gz) |
| ⟨4,9,29⟩ | **702** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/4x9x29_m702_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x9x29_702.txt.gz) · [Maple](maple/rectangular_windows/4x9x29_rank702_tensor.mpl.gz) |
| ⟨4,9,30⟩ | **720** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x9x30_m720_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x9x30_720.txt.gz) · [Maple](maple/rectangular_windows/4x9x30_rank720_tensor.mpl.gz) |
| ⟨4,9,31⟩ | **750** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/4x9x31_m750_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x9x31_750.txt.gz) · [Maple](maple/rectangular_windows/4x9x31_rank750_tensor.mpl.gz) |
| ⟨4,9,32⟩ | **768** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x9x32_m768_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x9x32_768.txt.gz) · [Maple](maple/rectangular_windows/4x9x32_rank768_tensor.mpl.gz) |
| ⟨4,10,22⟩ | **583** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x10x22_m583_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x10x22_583.txt.gz) · [Maple](maple/rectangular_windows/4x10x22_rank583_tensor.mpl.gz) |
| ⟨4,10,23⟩ | **617** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/4x10x23_m617_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x10x23_617.txt.gz) · [Maple](maple/rectangular_windows/4x10x23_rank617_tensor.mpl.gz) |
| ⟨4,10,24⟩ | **636** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x10x24_m636_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x10x24_636.txt.gz) · [Maple](maple/rectangular_windows/4x10x24_rank636_tensor.mpl.gz) |
| ⟨4,10,25⟩ | **670** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/4x10x25_m670_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x10x25_670.txt.gz) · [Maple](maple/rectangular_windows/4x10x25_rank670_tensor.mpl.gz) |
| ⟨4,10,26⟩ | **689** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x10x26_m689_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x10x26_689.txt.gz) · [Maple](maple/rectangular_windows/4x10x26_rank689_tensor.mpl.gz) |
| ⟨4,10,27⟩ | **723** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/4x10x27_m723_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x10x27_723.txt.gz) · [Maple](maple/rectangular_windows/4x10x27_rank723_tensor.mpl.gz) |
| ⟨4,10,28⟩ | **742** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x10x28_m742_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x10x28_742.txt.gz) · [Maple](maple/rectangular_windows/4x10x28_rank742_tensor.mpl.gz) |
| ⟨4,10,29⟩ | **776** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/4x10x29_m776_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x10x29_776.txt.gz) · [Maple](maple/rectangular_windows/4x10x29_rank776_tensor.mpl.gz) |
| ⟨4,10,30⟩ | **795** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x10x30_m795_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x10x30_795.txt.gz) · [Maple](maple/rectangular_windows/4x10x30_rank795_tensor.mpl.gz) |
| ⟨4,10,31⟩ | **829** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/4x10x31_m829_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x10x31_829.txt.gz) · [Maple](maple/rectangular_windows/4x10x31_rank829_tensor.mpl.gz) |
| ⟨4,10,32⟩ | **848** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x10x32_m848_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x10x32_848.txt.gz) · [Maple](maple/rectangular_windows/4x10x32_rank848_tensor.mpl.gz) |
| ⟨4,11,24⟩ | **696** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x11x24_m696_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x11x24_696.txt.gz) · [Maple](maple/rectangular_windows/4x11x24_rank696_tensor.mpl.gz) |
| ⟨4,11,25⟩ | **734** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/4x11x25_m734_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x11x25_734.txt.gz) · [Maple](maple/rectangular_windows/4x11x25_rank734_tensor.mpl.gz) |
| ⟨4,11,26⟩ | **754** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x11x26_m754_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x11x26_754.txt.gz) · [Maple](maple/rectangular_windows/4x11x26_rank754_tensor.mpl.gz) |
| ⟨4,11,27⟩ | **792** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/4x11x27_m792_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x11x27_792.txt.gz) · [Maple](maple/rectangular_windows/4x11x27_rank792_tensor.mpl.gz) |
| ⟨4,11,28⟩ | **812** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x11x28_m812_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x11x28_812.txt.gz) · [Maple](maple/rectangular_windows/4x11x28_rank812_tensor.mpl.gz) |
| ⟨4,11,29⟩ | **850** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/4x11x29_m850_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x11x29_850.txt.gz) · [Maple](maple/rectangular_windows/4x11x29_rank850_tensor.mpl.gz) |
| ⟨4,11,30⟩ | **870** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x11x30_m870_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x11x30_870.txt.gz) · [Maple](maple/rectangular_windows/4x11x30_rank870_tensor.mpl.gz) |
| ⟨4,11,31⟩ | **908** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/4x11x31_m908_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x11x31_908.txt.gz) · [Maple](maple/rectangular_windows/4x11x31_rank908_tensor.mpl.gz) |
| ⟨4,11,32⟩ | **928** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x11x32_m928_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x11x32_928.txt.gz) · [Maple](maple/rectangular_windows/4x11x32_rank928_tensor.mpl.gz) |
| ⟨4,12,26⟩ | **819** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x12x26_m819_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x12x26_819.txt.gz) · [Maple](maple/rectangular_windows/4x12x26_rank819_tensor.mpl.gz) |
| ⟨4,12,28⟩ | **882** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x12x28_m882_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x12x28_882.txt.gz) · [Maple](maple/rectangular_windows/4x12x28_rank882_tensor.mpl.gz) |
| ⟨4,12,30⟩ | **945** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x12x30_m945_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x12x30_945.txt.gz) · [Maple](maple/rectangular_windows/4x12x30_rank945_tensor.mpl.gz) |
| ⟨4,13,28⟩ | **952** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x13x28_m952_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x13x28_952.txt.gz) · [Maple](maple/rectangular_windows/4x13x28_rank952_tensor.mpl.gz) |
| ⟨4,13,29⟩ | **998** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/4x13x29_m998_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x13x29_998.txt.gz) · [Maple](maple/rectangular_windows/4x13x29_rank998_tensor.mpl.gz) |
| ⟨4,13,30⟩ | **1020** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x13x30_m1020_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x13x30_1020.txt.gz) · [Maple](maple/rectangular_windows/4x13x30_rank1020_tensor.mpl.gz) |
| ⟨4,13,31⟩ | **1066** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/4x13x31_m1066_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x13x31_1066.txt.gz) · [Maple](maple/rectangular_windows/4x13x31_rank1066_tensor.mpl.gz) |
| ⟨4,13,32⟩ | **1088** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/4x13x32_m1088_Q.json.gz) · [TXT](../schemes/rectangular_windows/4x13x32_1088.txt.gz) · [Maple](maple/rectangular_windows/4x13x32_rank1088_tensor.mpl.gz) |
| ⟨5,5,14⟩ | **238** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x5x14_m238_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x5x14_238.txt.gz) · [Maple](maple/rectangular_windows/5x5x14_rank238_tensor.mpl.gz) |
| ⟨5,5,15⟩ | **261** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x5x15_m261_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x5x15_261.txt.gz) · [Maple](maple/rectangular_windows/5x5x15_rank261_tensor.mpl.gz) |
| ⟨5,5,16⟩ | **272** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x5x16_m272_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x5x16_272.txt.gz) · [Maple](maple/rectangular_windows/5x5x16_rank272_tensor.mpl.gz) |
| ⟨5,5,17⟩ | **295** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x5x17_m295_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x5x17_295.txt.gz) · [Maple](maple/rectangular_windows/5x5x17_rank295_tensor.mpl.gz) |
| ⟨5,5,18⟩ | **306** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x5x18_m306_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x5x18_306.txt.gz) · [Maple](maple/rectangular_windows/5x5x18_rank306_tensor.mpl.gz) |
| ⟨5,5,19⟩ | **329** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x5x19_m329_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x5x19_329.txt.gz) · [Maple](maple/rectangular_windows/5x5x19_rank329_tensor.mpl.gz) |
| ⟨5,5,20⟩ | **340** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x5x20_m340_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x5x20_340.txt.gz) · [Maple](maple/rectangular_windows/5x5x20_rank340_tensor.mpl.gz) |
| ⟨5,5,21⟩ | **363** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x5x21_m363_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x5x21_363.txt.gz) · [Maple](maple/rectangular_windows/5x5x21_rank363_tensor.mpl.gz) |
| ⟨5,5,22⟩ | **374** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x5x22_m374_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x5x22_374.txt.gz) · [Maple](maple/rectangular_windows/5x5x22_rank374_tensor.mpl.gz) |
| ⟨5,5,23⟩ | **397** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x5x23_m397_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x5x23_397.txt.gz) · [Maple](maple/rectangular_windows/5x5x23_rank397_tensor.mpl.gz) |
| ⟨5,5,26⟩ | **442** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x5x26_m442_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x5x26_442.txt.gz) · [Maple](maple/rectangular_windows/5x5x26_rank442_tensor.mpl.gz) |
| ⟨5,5,27⟩ | **465** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x5x27_m465_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x5x27_465.txt.gz) · [Maple](maple/rectangular_windows/5x5x27_rank465_tensor.mpl.gz) |
| ⟨5,5,28⟩ | **476** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x5x28_m476_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x5x28_476.txt.gz) · [Maple](maple/rectangular_windows/5x5x28_rank476_tensor.mpl.gz) |
| ⟨5,5,29⟩ | **499** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x5x29_m499_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x5x29_499.txt.gz) · [Maple](maple/rectangular_windows/5x5x29_rank499_tensor.mpl.gz) |
| ⟨5,5,30⟩ | **510** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x5x30_m510_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x5x30_510.txt.gz) · [Maple](maple/rectangular_windows/5x5x30_rank510_tensor.mpl.gz) |
| ⟨5,5,31⟩ | **533** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x5x31_m533_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x5x31_533.txt.gz) · [Maple](maple/rectangular_windows/5x5x31_rank533_tensor.mpl.gz) |
| ⟨5,5,32⟩ | **544** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x5x32_m544_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x5x32_544.txt.gz) · [Maple](maple/rectangular_windows/5x5x32_rank544_tensor.mpl.gz) |
| ⟨5,6,14⟩ | **280** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x6x14_m280_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x6x14_280.txt.gz) · [Maple](maple/rectangular_windows/5x6x14_rank280_tensor.mpl.gz) |
| ⟨5,6,15⟩ | **307** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x6x15_m307_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x6x15_307.txt.gz) · [Maple](maple/rectangular_windows/5x6x15_rank307_tensor.mpl.gz) |
| ⟨5,6,16⟩ | **320** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x6x16_m320_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x6x16_320.txt.gz) · [Maple](maple/rectangular_windows/5x6x16_rank320_tensor.mpl.gz) |
| ⟨5,6,17⟩ | **347** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x6x17_m347_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x6x17_347.txt.gz) · [Maple](maple/rectangular_windows/5x6x17_rank347_tensor.mpl.gz) |
| ⟨5,6,18⟩ | **360** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x6x18_m360_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x6x18_360.txt.gz) · [Maple](maple/rectangular_windows/5x6x18_rank360_tensor.mpl.gz) |
| ⟨5,6,19⟩ | **387** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x6x19_m387_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x6x19_387.txt.gz) · [Maple](maple/rectangular_windows/5x6x19_rank387_tensor.mpl.gz) |
| ⟨5,6,20⟩ | **400** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x6x20_m400_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x6x20_400.txt.gz) · [Maple](maple/rectangular_windows/5x6x20_rank400_tensor.mpl.gz) |
| ⟨5,6,21⟩ | **427** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x6x21_m427_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x6x21_427.txt.gz) · [Maple](maple/rectangular_windows/5x6x21_rank427_tensor.mpl.gz) |
| ⟨5,6,22⟩ | **440** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x6x22_m440_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x6x22_440.txt.gz) · [Maple](maple/rectangular_windows/5x6x22_rank440_tensor.mpl.gz) |
| ⟨5,6,23⟩ | **467** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x6x23_m467_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x6x23_467.txt.gz) · [Maple](maple/rectangular_windows/5x6x23_rank467_tensor.mpl.gz) |
| ⟨5,6,24⟩ | **480** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x6x24_m480_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x6x24_480.txt.gz) · [Maple](maple/rectangular_windows/5x6x24_rank480_tensor.mpl.gz) |
| ⟨5,6,25⟩ | **507** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x6x25_m507_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x6x25_507.txt.gz) · [Maple](maple/rectangular_windows/5x6x25_rank507_tensor.mpl.gz) |
| ⟨5,6,26⟩ | **520** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x6x26_m520_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x6x26_520.txt.gz) · [Maple](maple/rectangular_windows/5x6x26_rank520_tensor.mpl.gz) |
| ⟨5,6,27⟩ | **547** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x6x27_m547_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x6x27_547.txt.gz) · [Maple](maple/rectangular_windows/5x6x27_rank547_tensor.mpl.gz) |
| ⟨5,6,28⟩ | **560** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x6x28_m560_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x6x28_560.txt.gz) · [Maple](maple/rectangular_windows/5x6x28_rank560_tensor.mpl.gz) |
| ⟨5,6,29⟩ | **587** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x6x29_m587_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x6x29_587.txt.gz) · [Maple](maple/rectangular_windows/5x6x29_rank587_tensor.mpl.gz) |
| ⟨5,6,30⟩ | **600** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x6x30_m600_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x6x30_600.txt.gz) · [Maple](maple/rectangular_windows/5x6x30_rank600_tensor.mpl.gz) |
| ⟨5,6,31⟩ | **627** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x6x31_m627_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x6x31_627.txt.gz) · [Maple](maple/rectangular_windows/5x6x31_rank627_tensor.mpl.gz) |
| ⟨5,6,32⟩ | **640** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x6x32_m640_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x6x32_640.txt.gz) · [Maple](maple/rectangular_windows/5x6x32_rank640_tensor.mpl.gz) |
| ⟨5,7,16⟩ | **368** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x7x16_m368_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x7x16_368.txt.gz) · [Maple](maple/rectangular_windows/5x7x16_rank368_tensor.mpl.gz) |
| ⟨5,7,17⟩ | **398** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x7x17_m398_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x7x17_398.txt.gz) · [Maple](maple/rectangular_windows/5x7x17_rank398_tensor.mpl.gz) |
| ⟨5,7,18⟩ | **414** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x7x18_m414_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x7x18_414.txt.gz) · [Maple](maple/rectangular_windows/5x7x18_rank414_tensor.mpl.gz) |
| ⟨5,7,19⟩ | **444** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x7x19_m444_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x7x19_444.txt.gz) · [Maple](maple/rectangular_windows/5x7x19_rank444_tensor.mpl.gz) |
| ⟨5,7,20⟩ | **460** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x7x20_m460_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x7x20_460.txt.gz) · [Maple](maple/rectangular_windows/5x7x20_rank460_tensor.mpl.gz) |
| ⟨5,7,21⟩ | **490** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x7x21_m490_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x7x21_490.txt.gz) · [Maple](maple/rectangular_windows/5x7x21_rank490_tensor.mpl.gz) |
| ⟨5,7,22⟩ | **506** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x7x22_m506_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x7x22_506.txt.gz) · [Maple](maple/rectangular_windows/5x7x22_rank506_tensor.mpl.gz) |
| ⟨5,7,23⟩ | **536** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x7x23_m536_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x7x23_536.txt.gz) · [Maple](maple/rectangular_windows/5x7x23_rank536_tensor.mpl.gz) |
| ⟨5,7,24⟩ | **552** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x7x24_m552_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x7x24_552.txt.gz) · [Maple](maple/rectangular_windows/5x7x24_rank552_tensor.mpl.gz) |
| ⟨5,7,25⟩ | **582** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x7x25_m582_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x7x25_582.txt.gz) · [Maple](maple/rectangular_windows/5x7x25_rank582_tensor.mpl.gz) |
| ⟨5,7,26⟩ | **598** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x7x26_m598_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x7x26_598.txt.gz) · [Maple](maple/rectangular_windows/5x7x26_rank598_tensor.mpl.gz) |
| ⟨5,7,27⟩ | **628** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x7x27_m628_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x7x27_628.txt.gz) · [Maple](maple/rectangular_windows/5x7x27_rank628_tensor.mpl.gz) |
| ⟨5,7,28⟩ | **644** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x7x28_m644_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x7x28_644.txt.gz) · [Maple](maple/rectangular_windows/5x7x28_rank644_tensor.mpl.gz) |
| ⟨5,7,29⟩ | **674** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x7x29_m674_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x7x29_674.txt.gz) · [Maple](maple/rectangular_windows/5x7x29_rank674_tensor.mpl.gz) |
| ⟨5,7,30⟩ | **690** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x7x30_m690_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x7x30_690.txt.gz) · [Maple](maple/rectangular_windows/5x7x30_rank690_tensor.mpl.gz) |
| ⟨5,7,31⟩ | **720** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x7x31_m720_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x7x31_720.txt.gz) · [Maple](maple/rectangular_windows/5x7x31_rank720_tensor.mpl.gz) |
| ⟨5,7,32⟩ | **736** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x7x32_m736_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x7x32_736.txt.gz) · [Maple](maple/rectangular_windows/5x7x32_rank736_tensor.mpl.gz) |
| ⟨5,8,18⟩ | **468** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x8x18_m468_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x8x18_468.txt.gz) · [Maple](maple/rectangular_windows/5x8x18_rank468_tensor.mpl.gz) |
| ⟨5,8,19⟩ | **503** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x8x19_m503_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x8x19_503.txt.gz) · [Maple](maple/rectangular_windows/5x8x19_rank503_tensor.mpl.gz) |
| ⟨5,8,20⟩ | **520** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x8x20_m520_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x8x20_520.txt.gz) · [Maple](maple/rectangular_windows/5x8x20_rank520_tensor.mpl.gz) |
| ⟨5,8,21⟩ | **555** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x8x21_m555_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x8x21_555.txt.gz) · [Maple](maple/rectangular_windows/5x8x21_rank555_tensor.mpl.gz) |
| ⟨5,8,22⟩ | **572** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x8x22_m572_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x8x22_572.txt.gz) · [Maple](maple/rectangular_windows/5x8x22_rank572_tensor.mpl.gz) |
| ⟨5,8,23⟩ | **607** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x8x23_m607_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x8x23_607.txt.gz) · [Maple](maple/rectangular_windows/5x8x23_rank607_tensor.mpl.gz) |
| ⟨5,8,24⟩ | **624** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x8x24_m624_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x8x24_624.txt.gz) · [Maple](maple/rectangular_windows/5x8x24_rank624_tensor.mpl.gz) |
| ⟨5,8,25⟩ | **659** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x8x25_m659_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x8x25_659.txt.gz) · [Maple](maple/rectangular_windows/5x8x25_rank659_tensor.mpl.gz) |
| ⟨5,8,26⟩ | **676** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x8x26_m676_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x8x26_676.txt.gz) · [Maple](maple/rectangular_windows/5x8x26_rank676_tensor.mpl.gz) |
| ⟨5,8,27⟩ | **711** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x8x27_m711_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x8x27_711.txt.gz) · [Maple](maple/rectangular_windows/5x8x27_rank711_tensor.mpl.gz) |
| ⟨5,8,28⟩ | **728** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x8x28_m728_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x8x28_728.txt.gz) · [Maple](maple/rectangular_windows/5x8x28_rank728_tensor.mpl.gz) |
| ⟨5,8,29⟩ | **763** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x8x29_m763_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x8x29_763.txt.gz) · [Maple](maple/rectangular_windows/5x8x29_rank763_tensor.mpl.gz) |
| ⟨5,8,30⟩ | **780** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x8x30_m780_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x8x30_780.txt.gz) · [Maple](maple/rectangular_windows/5x8x30_rank780_tensor.mpl.gz) |
| ⟨5,8,31⟩ | **815** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x8x31_m815_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x8x31_815.txt.gz) · [Maple](maple/rectangular_windows/5x8x31_rank815_tensor.mpl.gz) |
| ⟨5,8,32⟩ | **832** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x8x32_m832_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x8x32_832.txt.gz) · [Maple](maple/rectangular_windows/5x8x32_rank832_tensor.mpl.gz) |
| ⟨5,9,20⟩ | **580** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x9x20_m580_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x9x20_580.txt.gz) · [Maple](maple/rectangular_windows/5x9x20_rank580_tensor.mpl.gz) |
| ⟨5,9,21⟩ | **617** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x9x21_m617_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x9x21_617.txt.gz) · [Maple](maple/rectangular_windows/5x9x21_rank617_tensor.mpl.gz) |
| ⟨5,9,22⟩ | **638** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x9x22_m638_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x9x22_638.txt.gz) · [Maple](maple/rectangular_windows/5x9x22_rank638_tensor.mpl.gz) |
| ⟨5,9,23⟩ | **675** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x9x23_m675_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x9x23_675.txt.gz) · [Maple](maple/rectangular_windows/5x9x23_rank675_tensor.mpl.gz) |
| ⟨5,9,24⟩ | **696** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x9x24_m696_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x9x24_696.txt.gz) · [Maple](maple/rectangular_windows/5x9x24_rank696_tensor.mpl.gz) |
| ⟨5,9,25⟩ | **733** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x9x25_m733_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x9x25_733.txt.gz) · [Maple](maple/rectangular_windows/5x9x25_rank733_tensor.mpl.gz) |
| ⟨5,9,26⟩ | **754** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x9x26_m754_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x9x26_754.txt.gz) · [Maple](maple/rectangular_windows/5x9x26_rank754_tensor.mpl.gz) |
| ⟨5,9,27⟩ | **791** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x9x27_m791_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x9x27_791.txt.gz) · [Maple](maple/rectangular_windows/5x9x27_rank791_tensor.mpl.gz) |
| ⟨5,9,28⟩ | **812** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x9x28_m812_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x9x28_812.txt.gz) · [Maple](maple/rectangular_windows/5x9x28_rank812_tensor.mpl.gz) |
| ⟨5,9,29⟩ | **849** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x9x29_m849_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x9x29_849.txt.gz) · [Maple](maple/rectangular_windows/5x9x29_rank849_tensor.mpl.gz) |
| ⟨5,9,30⟩ | **870** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x9x30_m870_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x9x30_870.txt.gz) · [Maple](maple/rectangular_windows/5x9x30_rank870_tensor.mpl.gz) |
| ⟨5,9,31⟩ | **907** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x9x31_m907_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x9x31_907.txt.gz) · [Maple](maple/rectangular_windows/5x9x31_rank907_tensor.mpl.gz) |
| ⟨5,9,32⟩ | **928** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x9x32_m928_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x9x32_928.txt.gz) · [Maple](maple/rectangular_windows/5x9x32_rank928_tensor.mpl.gz) |
| ⟨5,10,22⟩ | **704** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x10x22_m704_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x10x22_704.txt.gz) · [Maple](maple/rectangular_windows/5x10x22_rank704_tensor.mpl.gz) |
| ⟨5,10,23⟩ | **746** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x10x23_m746_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x10x23_746.txt.gz) · [Maple](maple/rectangular_windows/5x10x23_rank746_tensor.mpl.gz) |
| ⟨5,10,24⟩ | **768** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x10x24_m768_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x10x24_768.txt.gz) · [Maple](maple/rectangular_windows/5x10x24_rank768_tensor.mpl.gz) |
| ⟨5,10,25⟩ | **810** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x10x25_m810_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x10x25_810.txt.gz) · [Maple](maple/rectangular_windows/5x10x25_rank810_tensor.mpl.gz) |
| ⟨5,10,26⟩ | **832** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x10x26_m832_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x10x26_832.txt.gz) · [Maple](maple/rectangular_windows/5x10x26_rank832_tensor.mpl.gz) |
| ⟨5,10,27⟩ | **874** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x10x27_m874_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x10x27_874.txt.gz) · [Maple](maple/rectangular_windows/5x10x27_rank874_tensor.mpl.gz) |
| ⟨5,10,28⟩ | **896** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x10x28_m896_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x10x28_896.txt.gz) · [Maple](maple/rectangular_windows/5x10x28_rank896_tensor.mpl.gz) |
| ⟨5,10,29⟩ | **938** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x10x29_m938_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x10x29_938.txt.gz) · [Maple](maple/rectangular_windows/5x10x29_rank938_tensor.mpl.gz) |
| ⟨5,10,30⟩ | **960** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x10x30_m960_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x10x30_960.txt.gz) · [Maple](maple/rectangular_windows/5x10x30_rank960_tensor.mpl.gz) |
| ⟨5,10,31⟩ | **1002** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x10x31_m1002_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x10x31_1002.txt.gz) · [Maple](maple/rectangular_windows/5x10x31_rank1002_tensor.mpl.gz) |
| ⟨5,10,32⟩ | **1024** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x10x32_m1024_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x10x32_1024.txt.gz) · [Maple](maple/rectangular_windows/5x10x32_rank1024_tensor.mpl.gz) |
| ⟨5,11,25⟩ | **885** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x11x25_m885_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x11x25_885.txt.gz) · [Maple](maple/rectangular_windows/5x11x25_rank885_tensor.mpl.gz) |
| ⟨5,11,26⟩ | **910** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x11x26_m910_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x11x26_910.txt.gz) · [Maple](maple/rectangular_windows/5x11x26_rank910_tensor.mpl.gz) |
| ⟨5,11,27⟩ | **955** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x11x27_m955_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x11x27_955.txt.gz) · [Maple](maple/rectangular_windows/5x11x27_rank955_tensor.mpl.gz) |
| ⟨5,11,28⟩ | **980** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x11x28_m980_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x11x28_980.txt.gz) · [Maple](maple/rectangular_windows/5x11x28_rank980_tensor.mpl.gz) |
| ⟨5,11,29⟩ | **1025** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x11x29_m1025_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x11x29_1025.txt.gz) · [Maple](maple/rectangular_windows/5x11x29_rank1025_tensor.mpl.gz) |
| ⟨5,11,30⟩ | **1050** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x11x30_m1050_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x11x30_1050.txt.gz) · [Maple](maple/rectangular_windows/5x11x30_rank1050_tensor.mpl.gz) |
| ⟨5,11,31⟩ | **1095** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x11x31_m1095_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x11x31_1095.txt.gz) · [Maple](maple/rectangular_windows/5x11x31_rank1095_tensor.mpl.gz) |
| ⟨5,11,32⟩ | **1120** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x11x32_m1120_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x11x32_1120.txt.gz) · [Maple](maple/rectangular_windows/5x11x32_rank1120_tensor.mpl.gz) |
| ⟨5,12,26⟩ | **988** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x12x26_m988_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x12x26_988.txt.gz) · [Maple](maple/rectangular_windows/5x12x26_rank988_tensor.mpl.gz) |
| ⟨5,12,27⟩ | **1038** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x12x27_m1038_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x12x27_1038.txt.gz) · [Maple](maple/rectangular_windows/5x12x27_rank1038_tensor.mpl.gz) |
| ⟨5,12,28⟩ | **1064** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x12x28_m1064_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x12x28_1064.txt.gz) · [Maple](maple/rectangular_windows/5x12x28_rank1064_tensor.mpl.gz) |
| ⟨5,12,29⟩ | **1114** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x12x29_m1114_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x12x29_1114.txt.gz) · [Maple](maple/rectangular_windows/5x12x29_rank1114_tensor.mpl.gz) |
| ⟨5,12,30⟩ | **1140** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x12x30_m1140_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x12x30_1140.txt.gz) · [Maple](maple/rectangular_windows/5x12x30_rank1140_tensor.mpl.gz) |
| ⟨5,12,31⟩ | **1190** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x12x31_m1190_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x12x31_1190.txt.gz) · [Maple](maple/rectangular_windows/5x12x31_rank1190_tensor.mpl.gz) |
| ⟨5,12,32⟩ | **1216** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x12x32_m1216_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x12x32_1216.txt.gz) · [Maple](maple/rectangular_windows/5x12x32_rank1216_tensor.mpl.gz) |
| ⟨5,13,28⟩ | **1148** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x13x28_m1148_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x13x28_1148.txt.gz) · [Maple](maple/rectangular_windows/5x13x28_rank1148_tensor.mpl.gz) |
| ⟨5,13,29⟩ | **1203** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x13x29_m1203_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x13x29_1203.txt.gz) · [Maple](maple/rectangular_windows/5x13x29_rank1203_tensor.mpl.gz) |
| ⟨5,13,30⟩ | **1230** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x13x30_m1230_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x13x30_1230.txt.gz) · [Maple](maple/rectangular_windows/5x13x30_rank1230_tensor.mpl.gz) |
| ⟨5,13,31⟩ | **1285** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x13x31_m1285_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x13x31_1285.txt.gz) · [Maple](maple/rectangular_windows/5x13x31_rank1285_tensor.mpl.gz) |
| ⟨5,13,32⟩ | **1312** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x13x32_m1312_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x13x32_1312.txt.gz) · [Maple](maple/rectangular_windows/5x13x32_rank1312_tensor.mpl.gz) |
| ⟨5,14,30⟩ | **1320** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x14x30_m1320_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x14x30_1320.txt.gz) · [Maple](maple/rectangular_windows/5x14x30_rank1320_tensor.mpl.gz) |
| ⟨5,14,31⟩ | **1380** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/5x14x31_m1380_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x14x31_1380.txt.gz) · [Maple](maple/rectangular_windows/5x14x31_rank1380_tensor.mpl.gz) |
| ⟨5,14,32⟩ | **1408** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x14x32_m1408_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x14x32_1408.txt.gz) · [Maple](maple/rectangular_windows/5x14x32_rank1408_tensor.mpl.gz) |
| ⟨5,15,32⟩ | **1504** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/5x15x32_m1504_Q.json.gz) · [TXT](../schemes/rectangular_windows/5x15x32_1504.txt.gz) · [Maple](maple/rectangular_windows/5x15x32_rank1504_tensor.mpl.gz) |
| ⟨6,6,16⟩ | **376** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/6x6x16_m376_Q.json.gz) · [TXT](../schemes/rectangular_windows/6x6x16_376.txt.gz) · [Maple](maple/rectangular_windows/6x6x16_rank376_tensor.mpl.gz) |
| ⟨6,6,18⟩ | **423** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/6x6x18_m423_Q.json.gz) · [TXT](../schemes/rectangular_windows/6x6x18_423.txt.gz) · [Maple](maple/rectangular_windows/6x6x18_rank423_tensor.mpl.gz) |
| ⟨6,6,19⟩ | **456** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/6x6x19_m456_Q.json.gz) · [TXT](../schemes/rectangular_windows/6x6x19_456.txt.gz) · [Maple](maple/rectangular_windows/6x6x19_rank456_tensor.mpl.gz) |
| ⟨6,6,20⟩ | **470** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/6x6x20_m470_Q.json.gz) · [TXT](../schemes/rectangular_windows/6x6x20_470.txt.gz) · [Maple](maple/rectangular_windows/6x6x20_rank470_tensor.mpl.gz) |
| ⟨6,6,22⟩ | **517** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/6x6x22_m517_Q.json.gz) · [TXT](../schemes/rectangular_windows/6x6x22_517.txt.gz) · [Maple](maple/rectangular_windows/6x6x22_rank517_tensor.mpl.gz) |
| ⟨6,6,28⟩ | **656** | Q | column sum with rectangular windows | [JSON](../schemes/rectangular_windows/6x6x28_m656_Q.json.gz) · [TXT](../schemes/rectangular_windows/6x6x28_656.txt.gz) · [Maple](maple/rectangular_windows/6x6x28_rank656_tensor.mpl.gz) |
| ⟨6,6,30⟩ | **703** | Q | column sum with rectangular windows | [JSON](../schemes/rectangular_windows/6x6x30_m703_Q.json.gz) · [TXT](../schemes/rectangular_windows/6x6x30_703.txt.gz) · [Maple](maple/rectangular_windows/6x6x30_rank703_tensor.mpl.gz) |
| ⟨6,6,31⟩ | **736** | Q | column sum with rectangular windows | [JSON](../schemes/rectangular_windows/6x6x31_m736_Q.json.gz) · [TXT](../schemes/rectangular_windows/6x6x31_736.txt.gz) · [Maple](maple/rectangular_windows/6x6x31_rank736_tensor.mpl.gz) |
| ⟨6,6,32⟩ | **750** | Q | column sum with rectangular windows | [JSON](../schemes/rectangular_windows/6x6x32_m750_Q.json.gz) · [TXT](../schemes/rectangular_windows/6x6x32_750.txt.gz) · [Maple](maple/rectangular_windows/6x6x32_rank750_tensor.mpl.gz) |
| ⟨6,7,16⟩ | **432** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/6x7x16_m432_Q.json.gz) · [TXT](../schemes/rectangular_windows/6x7x16_432.txt.gz) · [Maple](maple/rectangular_windows/6x7x16_rank432_tensor.mpl.gz) |
| ⟨6,7,17⟩ | **468** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/6x7x17_m468_Q.json.gz) · [TXT](../schemes/rectangular_windows/6x7x17_468.txt.gz) · [Maple](maple/rectangular_windows/6x7x17_rank468_tensor.mpl.gz) |
| ⟨6,7,18⟩ | **486** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/6x7x18_m486_Q.json.gz) · [TXT](../schemes/rectangular_windows/6x7x18_486.txt.gz) · [Maple](maple/rectangular_windows/6x7x18_rank486_tensor.mpl.gz) |
| ⟨6,7,19⟩ | **522** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/6x7x19_m522_Q.json.gz) · [TXT](../schemes/rectangular_windows/6x7x19_522.txt.gz) · [Maple](maple/rectangular_windows/6x7x19_rank522_tensor.mpl.gz) |
| ⟨6,7,20⟩ | **540** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/6x7x20_m540_Q.json.gz) · [TXT](../schemes/rectangular_windows/6x7x20_540.txt.gz) · [Maple](maple/rectangular_windows/6x7x20_rank540_tensor.mpl.gz) |
| ⟨6,7,21⟩ | **576** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/6x7x21_m576_Q.json.gz) · [TXT](../schemes/rectangular_windows/6x7x21_576.txt.gz) · [Maple](maple/rectangular_windows/6x7x21_rank576_tensor.mpl.gz) |
| ⟨6,7,22⟩ | **594** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/6x7x22_m594_Q.json.gz) · [TXT](../schemes/rectangular_windows/6x7x22_594.txt.gz) · [Maple](maple/rectangular_windows/6x7x22_rank594_tensor.mpl.gz) |
| ⟨6,7,23⟩ | **630** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/6x7x23_m630_Q.json.gz) · [TXT](../schemes/rectangular_windows/6x7x23_630.txt.gz) · [Maple](maple/rectangular_windows/6x7x23_rank630_tensor.mpl.gz) |
| ⟨6,7,24⟩ | **648** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/6x7x24_m648_Q.json.gz) · [TXT](../schemes/rectangular_windows/6x7x24_648.txt.gz) · [Maple](maple/rectangular_windows/6x7x24_rank648_tensor.mpl.gz) |
| ⟨6,7,25⟩ | **684** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/6x7x25_m684_Q.json.gz) · [TXT](../schemes/rectangular_windows/6x7x25_684.txt.gz) · [Maple](maple/rectangular_windows/6x7x25_rank684_tensor.mpl.gz) |
| ⟨6,7,26⟩ | **702** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/6x7x26_m702_Q.json.gz) · [TXT](../schemes/rectangular_windows/6x7x26_702.txt.gz) · [Maple](maple/rectangular_windows/6x7x26_rank702_tensor.mpl.gz) |
| ⟨6,7,27⟩ | **738** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/6x7x27_m738_Q.json.gz) · [TXT](../schemes/rectangular_windows/6x7x27_738.txt.gz) · [Maple](maple/rectangular_windows/6x7x27_rank738_tensor.mpl.gz) |
| ⟨6,7,28⟩ | **756** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/6x7x28_m756_Q.json.gz) · [TXT](../schemes/rectangular_windows/6x7x28_756.txt.gz) · [Maple](maple/rectangular_windows/6x7x28_rank756_tensor.mpl.gz) |
| ⟨6,7,29⟩ | **792** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/6x7x29_m792_Q.json.gz) · [TXT](../schemes/rectangular_windows/6x7x29_792.txt.gz) · [Maple](maple/rectangular_windows/6x7x29_rank792_tensor.mpl.gz) |
| ⟨6,7,30⟩ | **810** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/6x7x30_m810_Q.json.gz) · [TXT](../schemes/rectangular_windows/6x7x30_810.txt.gz) · [Maple](maple/rectangular_windows/6x7x30_rank810_tensor.mpl.gz) |
| ⟨6,7,31⟩ | **846** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/6x7x31_m846_Q.json.gz) · [TXT](../schemes/rectangular_windows/6x7x31_846.txt.gz) · [Maple](maple/rectangular_windows/6x7x31_rank846_tensor.mpl.gz) |
| ⟨6,7,32⟩ | **864** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/6x7x32_m864_Q.json.gz) · [TXT](../schemes/rectangular_windows/6x7x32_864.txt.gz) · [Maple](maple/rectangular_windows/6x7x32_rank864_tensor.mpl.gz) |
| ⟨6,8,18⟩ | **549** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/6x8x18_m549_Q.json.gz) · [TXT](../schemes/rectangular_windows/6x8x18_549.txt.gz) · [Maple](maple/rectangular_windows/6x8x18_rank549_tensor.mpl.gz) |
| ⟨6,8,19⟩ | **591** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/6x8x19_m591_Q.json.gz) · [TXT](../schemes/rectangular_windows/6x8x19_591.txt.gz) · [Maple](maple/rectangular_windows/6x8x19_rank591_tensor.mpl.gz) |
| ⟨6,8,20⟩ | **610** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/6x8x20_m610_Q.json.gz) · [TXT](../schemes/rectangular_windows/6x8x20_610.txt.gz) · [Maple](maple/rectangular_windows/6x8x20_rank610_tensor.mpl.gz) |
| ⟨6,8,21⟩ | **652** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/6x8x21_m652_Q.json.gz) · [TXT](../schemes/rectangular_windows/6x8x21_652.txt.gz) · [Maple](maple/rectangular_windows/6x8x21_rank652_tensor.mpl.gz) |
| ⟨6,8,22⟩ | **671** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/6x8x22_m671_Q.json.gz) · [TXT](../schemes/rectangular_windows/6x8x22_671.txt.gz) · [Maple](maple/rectangular_windows/6x8x22_rank671_tensor.mpl.gz) |
| ⟨6,8,23⟩ | **713** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/6x8x23_m713_Q.json.gz) · [TXT](../schemes/rectangular_windows/6x8x23_713.txt.gz) · [Maple](maple/rectangular_windows/6x8x23_rank713_tensor.mpl.gz) |
| ⟨6,8,24⟩ | **732** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/6x8x24_m732_Q.json.gz) · [TXT](../schemes/rectangular_windows/6x8x24_732.txt.gz) · [Maple](maple/rectangular_windows/6x8x24_rank732_tensor.mpl.gz) |
| ⟨6,8,25⟩ | **774** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/6x8x25_m774_Q.json.gz) · [TXT](../schemes/rectangular_windows/6x8x25_774.txt.gz) · [Maple](maple/rectangular_windows/6x8x25_rank774_tensor.mpl.gz) |
| ⟨6,8,26⟩ | **793** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/6x8x26_m793_Q.json.gz) · [TXT](../schemes/rectangular_windows/6x8x26_793.txt.gz) · [Maple](maple/rectangular_windows/6x8x26_rank793_tensor.mpl.gz) |
| ⟨6,8,27⟩ | **835** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/6x8x27_m835_Q.json.gz) · [TXT](../schemes/rectangular_windows/6x8x27_835.txt.gz) · [Maple](maple/rectangular_windows/6x8x27_rank835_tensor.mpl.gz) |
| ⟨6,8,28⟩ | **854** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/6x8x28_m854_Q.json.gz) · [TXT](../schemes/rectangular_windows/6x8x28_854.txt.gz) · [Maple](maple/rectangular_windows/6x8x28_rank854_tensor.mpl.gz) |
| ⟨6,8,29⟩ | **896** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/6x8x29_m896_Q.json.gz) · [TXT](../schemes/rectangular_windows/6x8x29_896.txt.gz) · [Maple](maple/rectangular_windows/6x8x29_rank896_tensor.mpl.gz) |
| ⟨6,8,30⟩ | **915** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/6x8x30_m915_Q.json.gz) · [TXT](../schemes/rectangular_windows/6x8x30_915.txt.gz) · [Maple](maple/rectangular_windows/6x8x30_rank915_tensor.mpl.gz) |
| ⟨6,8,31⟩ | **957** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/6x8x31_m957_Q.json.gz) · [TXT](../schemes/rectangular_windows/6x8x31_957.txt.gz) · [Maple](maple/rectangular_windows/6x8x31_rank957_tensor.mpl.gz) |
| ⟨6,8,32⟩ | **976** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/6x8x32_m976_Q.json.gz) · [TXT](../schemes/rectangular_windows/6x8x32_976.txt.gz) · [Maple](maple/rectangular_windows/6x8x32_rank976_tensor.mpl.gz) |
| ⟨6,10,22⟩ | **825** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/6x10x22_m825_Q.json.gz) · [TXT](../schemes/rectangular_windows/6x10x22_825.txt.gz) · [Maple](maple/rectangular_windows/6x10x22_rank825_tensor.mpl.gz) |
| ⟨6,10,23⟩ | **876** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/6x10x23_m876_Q.json.gz) · [TXT](../schemes/rectangular_windows/6x10x23_876.txt.gz) · [Maple](maple/rectangular_windows/6x10x23_rank876_tensor.mpl.gz) |
| ⟨6,10,26⟩ | **975** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/6x10x26_m975_Q.json.gz) · [TXT](../schemes/rectangular_windows/6x10x26_975.txt.gz) · [Maple](maple/rectangular_windows/6x10x26_rank975_tensor.mpl.gz) |
| ⟨6,10,28⟩ | **1050** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/6x10x28_m1050_Q.json.gz) · [TXT](../schemes/rectangular_windows/6x10x28_1050.txt.gz) · [Maple](maple/rectangular_windows/6x10x28_rank1050_tensor.mpl.gz) |
| ⟨6,10,29⟩ | **1101** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/6x10x29_m1101_Q.json.gz) · [TXT](../schemes/rectangular_windows/6x10x29_1101.txt.gz) · [Maple](maple/rectangular_windows/6x10x29_rank1101_tensor.mpl.gz) |
| ⟨6,10,30⟩ | **1125** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/6x10x30_m1125_Q.json.gz) · [TXT](../schemes/rectangular_windows/6x10x30_1125.txt.gz) · [Maple](maple/rectangular_windows/6x10x30_rank1125_tensor.mpl.gz) |
| ⟨6,10,31⟩ | **1176** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/6x10x31_m1176_Q.json.gz) · [TXT](../schemes/rectangular_windows/6x10x31_1176.txt.gz) · [Maple](maple/rectangular_windows/6x10x31_rank1176_tensor.mpl.gz) |
| ⟨6,10,32⟩ | **1200** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/6x10x32_m1200_Q.json.gz) · [TXT](../schemes/rectangular_windows/6x10x32_1200.txt.gz) · [Maple](maple/rectangular_windows/6x10x32_rank1200_tensor.mpl.gz) |
| ⟨6,13,32⟩ | **1536** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/6x13x32_m1536_Q.json.gz) · [TXT](../schemes/rectangular_windows/6x13x32_1536.txt.gz) · [Maple](maple/rectangular_windows/6x13x32_rank1536_tensor.mpl.gz) |
| ⟨7,8,18⟩ | **630** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/7x8x18_m630_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x8x18_630.txt.gz) · [Maple](maple/rectangular_windows/7x8x18_rank630_tensor.mpl.gz) |
| ⟨7,8,19⟩ | **678** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/7x8x19_m678_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x8x19_678.txt.gz) · [Maple](maple/rectangular_windows/7x8x19_rank678_tensor.mpl.gz) |
| ⟨7,8,20⟩ | **700** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/7x8x20_m700_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x8x20_700.txt.gz) · [Maple](maple/rectangular_windows/7x8x20_rank700_tensor.mpl.gz) |
| ⟨7,8,21⟩ | **748** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/7x8x21_m748_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x8x21_748.txt.gz) · [Maple](maple/rectangular_windows/7x8x21_rank748_tensor.mpl.gz) |
| ⟨7,8,22⟩ | **770** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/7x8x22_m770_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x8x22_770.txt.gz) · [Maple](maple/rectangular_windows/7x8x22_rank770_tensor.mpl.gz) |
| ⟨7,8,23⟩ | **818** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/7x8x23_m818_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x8x23_818.txt.gz) · [Maple](maple/rectangular_windows/7x8x23_rank818_tensor.mpl.gz) |
| ⟨7,8,24⟩ | **840** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/7x8x24_m840_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x8x24_840.txt.gz) · [Maple](maple/rectangular_windows/7x8x24_rank840_tensor.mpl.gz) |
| ⟨7,8,25⟩ | **888** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/7x8x25_m888_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x8x25_888.txt.gz) · [Maple](maple/rectangular_windows/7x8x25_rank888_tensor.mpl.gz) |
| ⟨7,8,26⟩ | **910** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/7x8x26_m910_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x8x26_910.txt.gz) · [Maple](maple/rectangular_windows/7x8x26_rank910_tensor.mpl.gz) |
| ⟨7,8,27⟩ | **958** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/7x8x27_m958_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x8x27_958.txt.gz) · [Maple](maple/rectangular_windows/7x8x27_rank958_tensor.mpl.gz) |
| ⟨7,8,28⟩ | **980** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/7x8x28_m980_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x8x28_980.txt.gz) · [Maple](maple/rectangular_windows/7x8x28_rank980_tensor.mpl.gz) |
| ⟨7,8,29⟩ | **1028** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/7x8x29_m1028_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x8x29_1028.txt.gz) · [Maple](maple/rectangular_windows/7x8x29_rank1028_tensor.mpl.gz) |
| ⟨7,8,30⟩ | **1050** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/7x8x30_m1050_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x8x30_1050.txt.gz) · [Maple](maple/rectangular_windows/7x8x30_rank1050_tensor.mpl.gz) |
| ⟨7,8,31⟩ | **1098** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/7x8x31_m1098_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x8x31_1098.txt.gz) · [Maple](maple/rectangular_windows/7x8x31_rank1098_tensor.mpl.gz) |
| ⟨7,8,32⟩ | **1120** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/7x8x32_m1120_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x8x32_1120.txt.gz) · [Maple](maple/rectangular_windows/7x8x32_rank1120_tensor.mpl.gz) |
| ⟨7,9,20⟩ | **780** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/7x9x20_m780_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x9x20_780.txt.gz) · [Maple](maple/rectangular_windows/7x9x20_rank780_tensor.mpl.gz) |
| ⟨7,9,21⟩ | **832** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/7x9x21_m832_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x9x21_832.txt.gz) · [Maple](maple/rectangular_windows/7x9x21_rank832_tensor.mpl.gz) |
| ⟨7,9,22⟩ | **858** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/7x9x22_m858_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x9x22_858.txt.gz) · [Maple](maple/rectangular_windows/7x9x22_rank858_tensor.mpl.gz) |
| ⟨7,9,23⟩ | **910** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/7x9x23_m910_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x9x23_910.txt.gz) · [Maple](maple/rectangular_windows/7x9x23_rank910_tensor.mpl.gz) |
| ⟨7,9,24⟩ | **936** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/7x9x24_m936_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x9x24_936.txt.gz) · [Maple](maple/rectangular_windows/7x9x24_rank936_tensor.mpl.gz) |
| ⟨7,9,25⟩ | **988** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/7x9x25_m988_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x9x25_988.txt.gz) · [Maple](maple/rectangular_windows/7x9x25_rank988_tensor.mpl.gz) |
| ⟨7,9,26⟩ | **1014** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/7x9x26_m1014_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x9x26_1014.txt.gz) · [Maple](maple/rectangular_windows/7x9x26_rank1014_tensor.mpl.gz) |
| ⟨7,9,27⟩ | **1066** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/7x9x27_m1066_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x9x27_1066.txt.gz) · [Maple](maple/rectangular_windows/7x9x27_rank1066_tensor.mpl.gz) |
| ⟨7,9,28⟩ | **1092** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/7x9x28_m1092_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x9x28_1092.txt.gz) · [Maple](maple/rectangular_windows/7x9x28_rank1092_tensor.mpl.gz) |
| ⟨7,9,29⟩ | **1144** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/7x9x29_m1144_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x9x29_1144.txt.gz) · [Maple](maple/rectangular_windows/7x9x29_rank1144_tensor.mpl.gz) |
| ⟨7,9,30⟩ | **1170** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/7x9x30_m1170_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x9x30_1170.txt.gz) · [Maple](maple/rectangular_windows/7x9x30_rank1170_tensor.mpl.gz) |
| ⟨7,9,31⟩ | **1222** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/7x9x31_m1222_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x9x31_1222.txt.gz) · [Maple](maple/rectangular_windows/7x9x31_rank1222_tensor.mpl.gz) |
| ⟨7,9,32⟩ | **1248** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/7x9x32_m1248_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x9x32_1248.txt.gz) · [Maple](maple/rectangular_windows/7x9x32_rank1248_tensor.mpl.gz) |
| ⟨7,10,22⟩ | **946** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/7x10x22_m946_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x10x22_946.txt.gz) · [Maple](maple/rectangular_windows/7x10x22_rank946_tensor.mpl.gz) |
| ⟨7,10,23⟩ | **1005** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/7x10x23_m1005_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x10x23_1005.txt.gz) · [Maple](maple/rectangular_windows/7x10x23_rank1005_tensor.mpl.gz) |
| ⟨7,10,24⟩ | **1032** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/7x10x24_m1032_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x10x24_1032.txt.gz) · [Maple](maple/rectangular_windows/7x10x24_rank1032_tensor.mpl.gz) |
| ⟨7,10,25⟩ | **1091** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/7x10x25_m1091_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x10x25_1091.txt.gz) · [Maple](maple/rectangular_windows/7x10x25_rank1091_tensor.mpl.gz) |
| ⟨7,10,26⟩ | **1118** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/7x10x26_m1118_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x10x26_1118.txt.gz) · [Maple](maple/rectangular_windows/7x10x26_rank1118_tensor.mpl.gz) |
| ⟨7,10,27⟩ | **1177** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/7x10x27_m1177_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x10x27_1177.txt.gz) · [Maple](maple/rectangular_windows/7x10x27_rank1177_tensor.mpl.gz) |
| ⟨7,10,28⟩ | **1204** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/7x10x28_m1204_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x10x28_1204.txt.gz) · [Maple](maple/rectangular_windows/7x10x28_rank1204_tensor.mpl.gz) |
| ⟨7,10,29⟩ | **1263** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/7x10x29_m1263_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x10x29_1263.txt.gz) · [Maple](maple/rectangular_windows/7x10x29_rank1263_tensor.mpl.gz) |
| ⟨7,10,30⟩ | **1290** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/7x10x30_m1290_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x10x30_1290.txt.gz) · [Maple](maple/rectangular_windows/7x10x30_rank1290_tensor.mpl.gz) |
| ⟨7,10,31⟩ | **1349** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/7x10x31_m1349_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x10x31_1349.txt.gz) · [Maple](maple/rectangular_windows/7x10x31_rank1349_tensor.mpl.gz) |
| ⟨7,10,32⟩ | **1376** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/7x10x32_m1376_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x10x32_1376.txt.gz) · [Maple](maple/rectangular_windows/7x10x32_rank1376_tensor.mpl.gz) |
| ⟨7,11,24⟩ | **1128** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/7x11x24_m1128_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x11x24_1128.txt.gz) · [Maple](maple/rectangular_windows/7x11x24_rank1128_tensor.mpl.gz) |
| ⟨7,11,25⟩ | **1190** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/7x11x25_m1190_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x11x25_1190.txt.gz) · [Maple](maple/rectangular_windows/7x11x25_rank1190_tensor.mpl.gz) |
| ⟨7,11,26⟩ | **1222** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/7x11x26_m1222_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x11x26_1222.txt.gz) · [Maple](maple/rectangular_windows/7x11x26_rank1222_tensor.mpl.gz) |
| ⟨7,11,27⟩ | **1284** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/7x11x27_m1284_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x11x27_1284.txt.gz) · [Maple](maple/rectangular_windows/7x11x27_rank1284_tensor.mpl.gz) |
| ⟨7,11,28⟩ | **1316** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/7x11x28_m1316_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x11x28_1316.txt.gz) · [Maple](maple/rectangular_windows/7x11x28_rank1316_tensor.mpl.gz) |
| ⟨7,11,29⟩ | **1378** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/7x11x29_m1378_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x11x29_1378.txt.gz) · [Maple](maple/rectangular_windows/7x11x29_rank1378_tensor.mpl.gz) |
| ⟨7,11,30⟩ | **1410** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/7x11x30_m1410_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x11x30_1410.txt.gz) · [Maple](maple/rectangular_windows/7x11x30_rank1410_tensor.mpl.gz) |
| ⟨7,11,31⟩ | **1472** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/7x11x31_m1472_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x11x31_1472.txt.gz) · [Maple](maple/rectangular_windows/7x11x31_rank1472_tensor.mpl.gz) |
| ⟨7,11,32⟩ | **1504** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/7x11x32_m1504_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x11x32_1504.txt.gz) · [Maple](maple/rectangular_windows/7x11x32_rank1504_tensor.mpl.gz) |
| ⟨7,12,26⟩ | **1326** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/7x12x26_m1326_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x12x26_1326.txt.gz) · [Maple](maple/rectangular_windows/7x12x26_rank1326_tensor.mpl.gz) |
| ⟨7,12,27⟩ | **1395** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/7x12x27_m1395_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x12x27_1395.txt.gz) · [Maple](maple/rectangular_windows/7x12x27_rank1395_tensor.mpl.gz) |
| ⟨7,12,28⟩ | **1428** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/7x12x28_m1428_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x12x28_1428.txt.gz) · [Maple](maple/rectangular_windows/7x12x28_rank1428_tensor.mpl.gz) |
| ⟨7,12,29⟩ | **1497** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/7x12x29_m1497_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x12x29_1497.txt.gz) · [Maple](maple/rectangular_windows/7x12x29_rank1497_tensor.mpl.gz) |
| ⟨7,12,30⟩ | **1530** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/7x12x30_m1530_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x12x30_1530.txt.gz) · [Maple](maple/rectangular_windows/7x12x30_rank1530_tensor.mpl.gz) |
| ⟨7,12,31⟩ | **1599** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/7x12x31_m1599_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x12x31_1599.txt.gz) · [Maple](maple/rectangular_windows/7x12x31_rank1599_tensor.mpl.gz) |
| ⟨7,12,32⟩ | **1632** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/7x12x32_m1632_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x12x32_1632.txt.gz) · [Maple](maple/rectangular_windows/7x12x32_rank1632_tensor.mpl.gz) |
| ⟨7,13,28⟩ | **1540** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/7x13x28_m1540_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x13x28_1540.txt.gz) · [Maple](maple/rectangular_windows/7x13x28_rank1540_tensor.mpl.gz) |
| ⟨7,13,29⟩ | **1612** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/7x13x29_m1612_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x13x29_1612.txt.gz) · [Maple](maple/rectangular_windows/7x13x29_rank1612_tensor.mpl.gz) |
| ⟨7,13,30⟩ | **1650** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/7x13x30_m1650_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x13x30_1650.txt.gz) · [Maple](maple/rectangular_windows/7x13x30_rank1650_tensor.mpl.gz) |
| ⟨7,13,31⟩ | **1722** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/7x13x31_m1722_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x13x31_1722.txt.gz) · [Maple](maple/rectangular_windows/7x13x31_rank1722_tensor.mpl.gz) |
| ⟨7,13,32⟩ | **1760** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/7x13x32_m1760_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x13x32_1760.txt.gz) · [Maple](maple/rectangular_windows/7x13x32_rank1760_tensor.mpl.gz) |
| ⟨7,14,30⟩ | **1770** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/7x14x30_m1770_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x14x30_1770.txt.gz) · [Maple](maple/rectangular_windows/7x14x30_rank1770_tensor.mpl.gz) |
| ⟨7,14,31⟩ | **1849** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/7x14x31_m1849_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x14x31_1849.txt.gz) · [Maple](maple/rectangular_windows/7x14x31_rank1849_tensor.mpl.gz) |
| ⟨7,14,32⟩ | **1888** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/7x14x32_m1888_Q.json.gz) · [TXT](../schemes/rectangular_windows/7x14x32_1888.txt.gz) · [Maple](maple/rectangular_windows/7x14x32_rank1888_tensor.mpl.gz) |
| ⟨8,8,19⟩ | **767** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/8x8x19_m767_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x8x19_767.txt.gz) · [Maple](maple/rectangular_windows/8x8x19_rank767_tensor.mpl.gz) |
| ⟨8,8,20⟩ | **790** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/8x8x20_m790_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x8x20_790.txt.gz) · [Maple](maple/rectangular_windows/8x8x20_rank790_tensor.mpl.gz) |
| ⟨8,8,21⟩ | **846** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/8x8x21_m846_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x8x21_846.txt.gz) · [Maple](maple/rectangular_windows/8x8x21_rank846_tensor.mpl.gz) |
| ⟨8,8,22⟩ | **869** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/8x8x22_m869_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x8x22_869.txt.gz) · [Maple](maple/rectangular_windows/8x8x22_rank869_tensor.mpl.gz) |
| ⟨8,8,23⟩ | **925** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/8x8x23_m925_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x8x23_925.txt.gz) · [Maple](maple/rectangular_windows/8x8x23_rank925_tensor.mpl.gz) |
| ⟨8,8,24⟩ | **948** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/8x8x24_m948_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x8x24_948.txt.gz) · [Maple](maple/rectangular_windows/8x8x24_rank948_tensor.mpl.gz) |
| ⟨8,8,25⟩ | **1004** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/8x8x25_m1004_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x8x25_1004.txt.gz) · [Maple](maple/rectangular_windows/8x8x25_rank1004_tensor.mpl.gz) |
| ⟨8,8,26⟩ | **1027** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/8x8x26_m1027_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x8x26_1027.txt.gz) · [Maple](maple/rectangular_windows/8x8x26_rank1027_tensor.mpl.gz) |
| ⟨8,8,27⟩ | **1083** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/8x8x27_m1083_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x8x27_1083.txt.gz) · [Maple](maple/rectangular_windows/8x8x27_rank1083_tensor.mpl.gz) |
| ⟨8,8,28⟩ | **1106** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/8x8x28_m1106_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x8x28_1106.txt.gz) · [Maple](maple/rectangular_windows/8x8x28_rank1106_tensor.mpl.gz) |
| ⟨8,8,29⟩ | **1162** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/8x8x29_m1162_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x8x29_1162.txt.gz) · [Maple](maple/rectangular_windows/8x8x29_rank1162_tensor.mpl.gz) |
| ⟨8,8,30⟩ | **1185** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/8x8x30_m1185_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x8x30_1185.txt.gz) · [Maple](maple/rectangular_windows/8x8x30_rank1185_tensor.mpl.gz) |
| ⟨8,8,31⟩ | **1241** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/8x8x31_m1241_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x8x31_1241.txt.gz) · [Maple](maple/rectangular_windows/8x8x31_rank1241_tensor.mpl.gz) |
| ⟨8,8,32⟩ | **1264** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/8x8x32_m1264_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x8x32_1264.txt.gz) · [Maple](maple/rectangular_windows/8x8x32_rank1264_tensor.mpl.gz) |
| ⟨8,9,20⟩ | **880** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/8x9x20_m880_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x9x20_880.txt.gz) · [Maple](maple/rectangular_windows/8x9x20_rank880_tensor.mpl.gz) |
| ⟨8,9,21⟩ | **939** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/8x9x21_m939_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x9x21_939.txt.gz) · [Maple](maple/rectangular_windows/8x9x21_rank939_tensor.mpl.gz) |
| ⟨8,9,22⟩ | **968** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/8x9x22_m968_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x9x22_968.txt.gz) · [Maple](maple/rectangular_windows/8x9x22_rank968_tensor.mpl.gz) |
| ⟨8,9,26⟩ | **1144** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/8x9x26_m1144_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x9x26_1144.txt.gz) · [Maple](maple/rectangular_windows/8x9x26_rank1144_tensor.mpl.gz) |
| ⟨8,9,28⟩ | **1232** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/8x9x28_m1232_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x9x28_1232.txt.gz) · [Maple](maple/rectangular_windows/8x9x28_rank1232_tensor.mpl.gz) |
| ⟨8,9,29⟩ | **1291** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/8x9x29_m1291_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x9x29_1291.txt.gz) · [Maple](maple/rectangular_windows/8x9x29_rank1291_tensor.mpl.gz) |
| ⟨8,9,30⟩ | **1320** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/8x9x30_m1320_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x9x30_1320.txt.gz) · [Maple](maple/rectangular_windows/8x9x30_rank1320_tensor.mpl.gz) |
| ⟨8,9,32⟩ | **1408** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/8x9x32_m1408_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x9x32_1408.txt.gz) · [Maple](maple/rectangular_windows/8x9x32_rank1408_tensor.mpl.gz) |
| ⟨8,10,22⟩ | **1067** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/8x10x22_m1067_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x10x22_1067.txt.gz) · [Maple](maple/rectangular_windows/8x10x22_rank1067_tensor.mpl.gz) |
| ⟨8,10,23⟩ | **1134** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/8x10x23_m1134_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x10x23_1134.txt.gz) · [Maple](maple/rectangular_windows/8x10x23_rank1134_tensor.mpl.gz) |
| ⟨8,10,24⟩ | **1164** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/8x10x24_m1164_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x10x24_1164.txt.gz) · [Maple](maple/rectangular_windows/8x10x24_rank1164_tensor.mpl.gz) |
| ⟨8,10,25⟩ | **1231** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/8x10x25_m1231_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x10x25_1231.txt.gz) · [Maple](maple/rectangular_windows/8x10x25_rank1231_tensor.mpl.gz) |
| ⟨8,10,26⟩ | **1261** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/8x10x26_m1261_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x10x26_1261.txt.gz) · [Maple](maple/rectangular_windows/8x10x26_rank1261_tensor.mpl.gz) |
| ⟨8,10,27⟩ | **1328** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/8x10x27_m1328_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x10x27_1328.txt.gz) · [Maple](maple/rectangular_windows/8x10x27_rank1328_tensor.mpl.gz) |
| ⟨8,10,28⟩ | **1358** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/8x10x28_m1358_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x10x28_1358.txt.gz) · [Maple](maple/rectangular_windows/8x10x28_rank1358_tensor.mpl.gz) |
| ⟨8,10,29⟩ | **1425** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/8x10x29_m1425_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x10x29_1425.txt.gz) · [Maple](maple/rectangular_windows/8x10x29_rank1425_tensor.mpl.gz) |
| ⟨8,10,30⟩ | **1455** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/8x10x30_m1455_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x10x30_1455.txt.gz) · [Maple](maple/rectangular_windows/8x10x30_rank1455_tensor.mpl.gz) |
| ⟨8,10,31⟩ | **1522** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/8x10x31_m1522_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x10x31_1522.txt.gz) · [Maple](maple/rectangular_windows/8x10x31_rank1522_tensor.mpl.gz) |
| ⟨8,10,32⟩ | **1552** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/8x10x32_m1552_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x10x32_1552.txt.gz) · [Maple](maple/rectangular_windows/8x10x32_rank1552_tensor.mpl.gz) |
| ⟨8,11,24⟩ | **1272** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/8x11x24_m1272_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x11x24_1272.txt.gz) · [Maple](maple/rectangular_windows/8x11x24_rank1272_tensor.mpl.gz) |
| ⟨8,11,25⟩ | **1343** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/8x11x25_m1343_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x11x25_1343.txt.gz) · [Maple](maple/rectangular_windows/8x11x25_rank1343_tensor.mpl.gz) |
| ⟨8,11,26⟩ | **1378** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/8x11x26_m1378_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x11x26_1378.txt.gz) · [Maple](maple/rectangular_windows/8x11x26_rank1378_tensor.mpl.gz) |
| ⟨8,11,27⟩ | **1449** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/8x11x27_m1449_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x11x27_1449.txt.gz) · [Maple](maple/rectangular_windows/8x11x27_rank1449_tensor.mpl.gz) |
| ⟨8,11,28⟩ | **1484** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/8x11x28_m1484_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x11x28_1484.txt.gz) · [Maple](maple/rectangular_windows/8x11x28_rank1484_tensor.mpl.gz) |
| ⟨8,11,29⟩ | **1555** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/8x11x29_m1555_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x11x29_1555.txt.gz) · [Maple](maple/rectangular_windows/8x11x29_rank1555_tensor.mpl.gz) |
| ⟨8,11,30⟩ | **1590** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/8x11x30_m1590_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x11x30_1590.txt.gz) · [Maple](maple/rectangular_windows/8x11x30_rank1590_tensor.mpl.gz) |
| ⟨8,11,31⟩ | **1661** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/8x11x31_m1661_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x11x31_1661.txt.gz) · [Maple](maple/rectangular_windows/8x11x31_rank1661_tensor.mpl.gz) |
| ⟨8,11,32⟩ | **1696** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/8x11x32_m1696_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x11x32_1696.txt.gz) · [Maple](maple/rectangular_windows/8x11x32_rank1696_tensor.mpl.gz) |
| ⟨8,12,26⟩ | **1495** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/8x12x26_m1495_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x12x26_1495.txt.gz) · [Maple](maple/rectangular_windows/8x12x26_rank1495_tensor.mpl.gz) |
| ⟨8,12,28⟩ | **1610** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/8x12x28_m1610_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x12x28_1610.txt.gz) · [Maple](maple/rectangular_windows/8x12x28_rank1610_tensor.mpl.gz) |
| ⟨8,12,32⟩ | **1840** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/8x12x32_m1840_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x12x32_1840.txt.gz) · [Maple](maple/rectangular_windows/8x12x32_rank1840_tensor.mpl.gz) |
| ⟨8,13,28⟩ | **1736** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/8x13x28_m1736_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x13x28_1736.txt.gz) · [Maple](maple/rectangular_windows/8x13x28_rank1736_tensor.mpl.gz) |
| ⟨8,13,29⟩ | **1823** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/8x13x29_m1823_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x13x29_1823.txt.gz) · [Maple](maple/rectangular_windows/8x13x29_rank1823_tensor.mpl.gz) |
| ⟨8,13,30⟩ | **1860** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/8x13x30_m1860_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x13x30_1860.txt.gz) · [Maple](maple/rectangular_windows/8x13x30_rank1860_tensor.mpl.gz) |
| ⟨8,13,31⟩ | **1947** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/8x13x31_m1947_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x13x31_1947.txt.gz) · [Maple](maple/rectangular_windows/8x13x31_rank1947_tensor.mpl.gz) |
| ⟨8,13,32⟩ | **1984** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/8x13x32_m1984_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x13x32_1984.txt.gz) · [Maple](maple/rectangular_windows/8x13x32_rank1984_tensor.mpl.gz) |
| ⟨8,14,30⟩ | **1995** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/8x14x30_m1995_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x14x30_1995.txt.gz) · [Maple](maple/rectangular_windows/8x14x30_rank1995_tensor.mpl.gz) |
| ⟨8,14,31⟩ | **2090** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/8x14x31_m2090_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x14x31_2090.txt.gz) · [Maple](maple/rectangular_windows/8x14x31_rank2090_tensor.mpl.gz) |
| ⟨8,14,32⟩ | **2128** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/8x14x32_m2128_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x14x32_2128.txt.gz) · [Maple](maple/rectangular_windows/8x14x32_rank2128_tensor.mpl.gz) |
| ⟨8,15,32⟩ | **2272** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/8x15x32_m2272_Q.json.gz) · [TXT](../schemes/rectangular_windows/8x15x32_2272.txt.gz) · [Maple](maple/rectangular_windows/8x15x32_rank2272_tensor.mpl.gz) |
| ⟨9,9,21⟩ | **1047** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/9x9x21_m1047_Q.json.gz) · [TXT](../schemes/rectangular_windows/9x9x21_1047.txt.gz) · [Maple](maple/rectangular_windows/9x9x21_rank1047_tensor.mpl.gz) |
| ⟨9,9,22⟩ | **1078** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/9x9x22_m1078_Q.json.gz) · [TXT](../schemes/rectangular_windows/9x9x22_1078.txt.gz) · [Maple](maple/rectangular_windows/9x9x22_rank1078_tensor.mpl.gz) |
| ⟨9,10,22⟩ | **1188** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/9x10x22_m1188_Q.json.gz) · [TXT](../schemes/rectangular_windows/9x10x22_1188.txt.gz) · [Maple](maple/rectangular_windows/9x10x22_rank1188_tensor.mpl.gz) |
| ⟨9,10,23⟩ | **1262** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/9x10x23_m1262_Q.json.gz) · [TXT](../schemes/rectangular_windows/9x10x23_1262.txt.gz) · [Maple](maple/rectangular_windows/9x10x23_rank1262_tensor.mpl.gz) |
| ⟨9,10,24⟩ | **1296** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/9x10x24_m1296_Q.json.gz) · [TXT](../schemes/rectangular_windows/9x10x24_1296.txt.gz) · [Maple](maple/rectangular_windows/9x10x24_rank1296_tensor.mpl.gz) |
| ⟨9,10,25⟩ | **1370** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/9x10x25_m1370_Q.json.gz) · [TXT](../schemes/rectangular_windows/9x10x25_1370.txt.gz) · [Maple](maple/rectangular_windows/9x10x25_rank1370_tensor.mpl.gz) |
| ⟨9,10,26⟩ | **1404** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/9x10x26_m1404_Q.json.gz) · [TXT](../schemes/rectangular_windows/9x10x26_1404.txt.gz) · [Maple](maple/rectangular_windows/9x10x26_rank1404_tensor.mpl.gz) |
| ⟨9,10,28⟩ | **1512** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/9x10x28_m1512_Q.json.gz) · [TXT](../schemes/rectangular_windows/9x10x28_1512.txt.gz) · [Maple](maple/rectangular_windows/9x10x28_rank1512_tensor.mpl.gz) |
| ⟨9,10,29⟩ | **1586** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/9x10x29_m1586_Q.json.gz) · [TXT](../schemes/rectangular_windows/9x10x29_1586.txt.gz) · [Maple](maple/rectangular_windows/9x10x29_rank1586_tensor.mpl.gz) |
| ⟨9,10,30⟩ | **1620** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/9x10x30_m1620_Q.json.gz) · [TXT](../schemes/rectangular_windows/9x10x30_1620.txt.gz) · [Maple](maple/rectangular_windows/9x10x30_rank1620_tensor.mpl.gz) |
| ⟨9,11,26⟩ | **1534** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/9x11x26_m1534_Q.json.gz) · [TXT](../schemes/rectangular_windows/9x11x26_1534.txt.gz) · [Maple](maple/rectangular_windows/9x11x26_rank1534_tensor.mpl.gz) |
| ⟨9,11,27⟩ | **1614** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/9x11x27_m1614_Q.json.gz) · [TXT](../schemes/rectangular_windows/9x11x27_1614.txt.gz) · [Maple](maple/rectangular_windows/9x11x27_rank1614_tensor.mpl.gz) |
| ⟨9,11,28⟩ | **1652** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/9x11x28_m1652_Q.json.gz) · [TXT](../schemes/rectangular_windows/9x11x28_1652.txt.gz) · [Maple](maple/rectangular_windows/9x11x28_rank1652_tensor.mpl.gz) |
| ⟨9,11,30⟩ | **1770** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/9x11x30_m1770_Q.json.gz) · [TXT](../schemes/rectangular_windows/9x11x30_1770.txt.gz) · [Maple](maple/rectangular_windows/9x11x30_rank1770_tensor.mpl.gz) |
| ⟨9,13,28⟩ | **1932** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/9x13x28_m1932_Q.json.gz) · [TXT](../schemes/rectangular_windows/9x13x28_1932.txt.gz) · [Maple](maple/rectangular_windows/9x13x28_rank1932_tensor.mpl.gz) |
| ⟨9,13,29⟩ | **2028** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/9x13x29_m2028_Q.json.gz) · [TXT](../schemes/rectangular_windows/9x13x29_2028.txt.gz) · [Maple](maple/rectangular_windows/9x13x29_rank2028_tensor.mpl.gz) |
| ⟨9,13,30⟩ | **2070** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/9x13x30_m2070_Q.json.gz) · [TXT](../schemes/rectangular_windows/9x13x30_2070.txt.gz) · [Maple](maple/rectangular_windows/9x13x30_rank2070_tensor.mpl.gz) |
| ⟨9,13,32⟩ | **2208** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/9x13x32_m2208_Q.json.gz) · [TXT](../schemes/rectangular_windows/9x13x32_2208.txt.gz) · [Maple](maple/rectangular_windows/9x13x32_rank2208_tensor.mpl.gz) |
| ⟨9,14,32⟩ | **2368** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/9x14x32_m2368_Q.json.gz) · [TXT](../schemes/rectangular_windows/9x14x32_2368.txt.gz) · [Maple](maple/rectangular_windows/9x14x32_rank2368_tensor.mpl.gz) |
| ⟨10,10,23⟩ | **1393** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/10x10x23_m1393_Q.json.gz) · [TXT](../schemes/rectangular_windows/10x10x23_1393.txt.gz) · [Maple](maple/rectangular_windows/10x10x23_rank1393_tensor.mpl.gz) |
| ⟨10,10,25⟩ | **1512** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/10x10x25_m1512_Q.json.gz) · [TXT](../schemes/rectangular_windows/10x10x25_1512.txt.gz) · [Maple](maple/rectangular_windows/10x10x25_rank1512_tensor.mpl.gz) |
| ⟨10,10,26⟩ | **1547** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/10x10x26_m1547_Q.json.gz) · [TXT](../schemes/rectangular_windows/10x10x26_1547.txt.gz) · [Maple](maple/rectangular_windows/10x10x26_rank1547_tensor.mpl.gz) |
| ⟨10,10,27⟩ | **1631** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/10x10x27_m1631_Q.json.gz) · [TXT](../schemes/rectangular_windows/10x10x27_1631.txt.gz) · [Maple](maple/rectangular_windows/10x10x27_rank1631_tensor.mpl.gz) |
| ⟨10,10,28⟩ | **1666** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/10x10x28_m1666_Q.json.gz) · [TXT](../schemes/rectangular_windows/10x10x28_1666.txt.gz) · [Maple](maple/rectangular_windows/10x10x28_rank1666_tensor.mpl.gz) |
| ⟨10,10,29⟩ | **1750** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/10x10x29_m1750_Q.json.gz) · [TXT](../schemes/rectangular_windows/10x10x29_1750.txt.gz) · [Maple](maple/rectangular_windows/10x10x29_rank1750_tensor.mpl.gz) |
| ⟨10,10,30⟩ | **1785** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/10x10x30_m1785_Q.json.gz) · [TXT](../schemes/rectangular_windows/10x10x30_1785.txt.gz) · [Maple](maple/rectangular_windows/10x10x30_rank1785_tensor.mpl.gz) |
| ⟨10,10,31⟩ | **1869** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/10x10x31_m1869_Q.json.gz) · [TXT](../schemes/rectangular_windows/10x10x31_1869.txt.gz) · [Maple](maple/rectangular_windows/10x10x31_rank1869_tensor.mpl.gz) |
| ⟨10,10,32⟩ | **1904** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/10x10x32_m1904_Q.json.gz) · [TXT](../schemes/rectangular_windows/10x10x32_1904.txt.gz) · [Maple](maple/rectangular_windows/10x10x32_rank1904_tensor.mpl.gz) |
| ⟨10,11,24⟩ | **1560** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/10x11x24_m1560_Q.json.gz) · [TXT](../schemes/rectangular_windows/10x11x24_1560.txt.gz) · [Maple](maple/rectangular_windows/10x11x24_rank1560_tensor.mpl.gz) |
| ⟨10,11,25⟩ | **1650** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/10x11x25_m1650_Q.json.gz) · [TXT](../schemes/rectangular_windows/10x11x25_1650.txt.gz) · [Maple](maple/rectangular_windows/10x11x25_rank1650_tensor.mpl.gz) |
| ⟨10,11,26⟩ | **1690** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/10x11x26_m1690_Q.json.gz) · [TXT](../schemes/rectangular_windows/10x11x26_1690.txt.gz) · [Maple](maple/rectangular_windows/10x11x26_rank1690_tensor.mpl.gz) |
| ⟨10,11,27⟩ | **1780** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/10x11x27_m1780_Q.json.gz) · [TXT](../schemes/rectangular_windows/10x11x27_1780.txt.gz) · [Maple](maple/rectangular_windows/10x11x27_rank1780_tensor.mpl.gz) |
| ⟨10,11,28⟩ | **1820** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/10x11x28_m1820_Q.json.gz) · [TXT](../schemes/rectangular_windows/10x11x28_1820.txt.gz) · [Maple](maple/rectangular_windows/10x11x28_rank1820_tensor.mpl.gz) |
| ⟨10,11,29⟩ | **1910** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/10x11x29_m1910_Q.json.gz) · [TXT](../schemes/rectangular_windows/10x11x29_1910.txt.gz) · [Maple](maple/rectangular_windows/10x11x29_rank1910_tensor.mpl.gz) |
| ⟨10,11,30⟩ | **1950** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/10x11x30_m1950_Q.json.gz) · [TXT](../schemes/rectangular_windows/10x11x30_1950.txt.gz) · [Maple](maple/rectangular_windows/10x11x30_rank1950_tensor.mpl.gz) |
| ⟨10,11,31⟩ | **2040** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/10x11x31_m2040_Q.json.gz) · [TXT](../schemes/rectangular_windows/10x11x31_2040.txt.gz) · [Maple](maple/rectangular_windows/10x11x31_rank2040_tensor.mpl.gz) |
| ⟨10,11,32⟩ | **2080** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/10x11x32_m2080_Q.json.gz) · [TXT](../schemes/rectangular_windows/10x11x32_2080.txt.gz) · [Maple](maple/rectangular_windows/10x11x32_rank2080_tensor.mpl.gz) |
| ⟨10,12,26⟩ | **1833** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/10x12x26_m1833_Q.json.gz) · [TXT](../schemes/rectangular_windows/10x12x26_1833.txt.gz) · [Maple](maple/rectangular_windows/10x12x26_rank1833_tensor.mpl.gz) |
| ⟨10,12,30⟩ | **2115** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/10x12x30_m2115_Q.json.gz) · [TXT](../schemes/rectangular_windows/10x12x30_2115.txt.gz) · [Maple](maple/rectangular_windows/10x12x30_rank2115_tensor.mpl.gz) |
| ⟨10,13,28⟩ | **2128** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/10x13x28_m2128_Q.json.gz) · [TXT](../schemes/rectangular_windows/10x13x28_2128.txt.gz) · [Maple](maple/rectangular_windows/10x13x28_rank2128_tensor.mpl.gz) |
| ⟨10,13,29⟩ | **2237** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/10x13x29_m2237_Q.json.gz) · [TXT](../schemes/rectangular_windows/10x13x29_2237.txt.gz) · [Maple](maple/rectangular_windows/10x13x29_rank2237_tensor.mpl.gz) |
| ⟨10,13,30⟩ | **2280** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/10x13x30_m2280_Q.json.gz) · [TXT](../schemes/rectangular_windows/10x13x30_2280.txt.gz) · [Maple](maple/rectangular_windows/10x13x30_rank2280_tensor.mpl.gz) |
| ⟨10,13,31⟩ | **2389** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/10x13x31_m2389_Q.json.gz) · [TXT](../schemes/rectangular_windows/10x13x31_2389.txt.gz) · [Maple](maple/rectangular_windows/10x13x31_rank2389_tensor.mpl.gz) |
| ⟨10,13,32⟩ | **2432** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/10x13x32_m2432_Q.json.gz) · [TXT](../schemes/rectangular_windows/10x13x32_2432.txt.gz) · [Maple](maple/rectangular_windows/10x13x32_rank2432_tensor.mpl.gz) |
| ⟨10,14,30⟩ | **2445** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/10x14x30_m2445_Q.json.gz) · [TXT](../schemes/rectangular_windows/10x14x30_2445.txt.gz) · [Maple](maple/rectangular_windows/10x14x30_rank2445_tensor.mpl.gz) |
| ⟨10,14,31⟩ | **2563** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/10x14x31_m2563_Q.json.gz) · [TXT](../schemes/rectangular_windows/10x14x31_2563.txt.gz) · [Maple](maple/rectangular_windows/10x14x31_rank2563_tensor.mpl.gz) |
| ⟨11,11,25⟩ | **1802** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/11x11x25_m1802_Q.json.gz) · [TXT](../schemes/rectangular_windows/11x11x25_1802.txt.gz) · [Maple](maple/rectangular_windows/11x11x25_rank1802_tensor.mpl.gz) |
| ⟨11,11,26⟩ | **1846** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/11x11x26_m1846_Q.json.gz) · [TXT](../schemes/rectangular_windows/11x11x26_1846.txt.gz) · [Maple](maple/rectangular_windows/11x11x26_rank1846_tensor.mpl.gz) |
| ⟨11,11,27⟩ | **1944** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/11x11x27_m1944_Q.json.gz) · [TXT](../schemes/rectangular_windows/11x11x27_1944.txt.gz) · [Maple](maple/rectangular_windows/11x11x27_rank1944_tensor.mpl.gz) |
| ⟨11,11,28⟩ | **1988** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/11x11x28_m1988_Q.json.gz) · [TXT](../schemes/rectangular_windows/11x11x28_1988.txt.gz) · [Maple](maple/rectangular_windows/11x11x28_rank1988_tensor.mpl.gz) |
| ⟨11,11,29⟩ | **2086** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/11x11x29_m2086_Q.json.gz) · [TXT](../schemes/rectangular_windows/11x11x29_2086.txt.gz) · [Maple](maple/rectangular_windows/11x11x29_rank2086_tensor.mpl.gz) |
| ⟨11,11,30⟩ | **2130** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/11x11x30_m2130_Q.json.gz) · [TXT](../schemes/rectangular_windows/11x11x30_2130.txt.gz) · [Maple](maple/rectangular_windows/11x11x30_rank2130_tensor.mpl.gz) |
| ⟨11,11,31⟩ | **2228** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/11x11x31_m2228_Q.json.gz) · [TXT](../schemes/rectangular_windows/11x11x31_2228.txt.gz) · [Maple](maple/rectangular_windows/11x11x31_rank2228_tensor.mpl.gz) |
| ⟨11,11,32⟩ | **2272** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/11x11x32_m2272_Q.json.gz) · [TXT](../schemes/rectangular_windows/11x11x32_2272.txt.gz) · [Maple](maple/rectangular_windows/11x11x32_rank2272_tensor.mpl.gz) |
| ⟨11,12,26⟩ | **2002** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/11x12x26_m2002_Q.json.gz) · [TXT](../schemes/rectangular_windows/11x12x26_2002.txt.gz) · [Maple](maple/rectangular_windows/11x12x26_rank2002_tensor.mpl.gz) |
| ⟨11,12,27⟩ | **2108** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/11x12x27_m2108_Q.json.gz) · [TXT](../schemes/rectangular_windows/11x12x27_2108.txt.gz) · [Maple](maple/rectangular_windows/11x12x27_rank2108_tensor.mpl.gz) |
| ⟨11,12,28⟩ | **2156** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/11x12x28_m2156_Q.json.gz) · [TXT](../schemes/rectangular_windows/11x12x28_2156.txt.gz) · [Maple](maple/rectangular_windows/11x12x28_rank2156_tensor.mpl.gz) |
| ⟨11,12,29⟩ | **2262** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/11x12x29_m2262_Q.json.gz) · [TXT](../schemes/rectangular_windows/11x12x29_2262.txt.gz) · [Maple](maple/rectangular_windows/11x12x29_rank2262_tensor.mpl.gz) |
| ⟨11,12,32⟩ | **2464** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/11x12x32_m2464_Q.json.gz) · [TXT](../schemes/rectangular_windows/11x12x32_2464.txt.gz) · [Maple](maple/rectangular_windows/11x12x32_rank2464_tensor.mpl.gz) |
| ⟨11,13,28⟩ | **2324** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/11x13x28_m2324_Q.json.gz) · [TXT](../schemes/rectangular_windows/11x13x28_2324.txt.gz) · [Maple](maple/rectangular_windows/11x13x28_rank2324_tensor.mpl.gz) |
| ⟨11,13,29⟩ | **2439** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/11x13x29_m2439_Q.json.gz) · [TXT](../schemes/rectangular_windows/11x13x29_2439.txt.gz) · [Maple](maple/rectangular_windows/11x13x29_rank2439_tensor.mpl.gz) |
| ⟨11,13,30⟩ | **2490** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/11x13x30_m2490_Q.json.gz) · [TXT](../schemes/rectangular_windows/11x13x30_2490.txt.gz) · [Maple](maple/rectangular_windows/11x13x30_rank2490_tensor.mpl.gz) |
| ⟨11,13,31⟩ | **2605** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/11x13x31_m2605_Q.json.gz) · [TXT](../schemes/rectangular_windows/11x13x31_2605.txt.gz) · [Maple](maple/rectangular_windows/11x13x31_rank2605_tensor.mpl.gz) |
| ⟨11,13,32⟩ | **2656** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/11x13x32_m2656_Q.json.gz) · [TXT](../schemes/rectangular_windows/11x13x32_2656.txt.gz) · [Maple](maple/rectangular_windows/11x13x32_rank2656_tensor.mpl.gz) |
| ⟨11,14,30⟩ | **2670** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/11x14x30_m2670_Q.json.gz) · [TXT](../schemes/rectangular_windows/11x14x30_2670.txt.gz) · [Maple](maple/rectangular_windows/11x14x30_rank2670_tensor.mpl.gz) |
| ⟨11,14,31⟩ | **2794** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/11x14x31_m2794_Q.json.gz) · [TXT](../schemes/rectangular_windows/11x14x31_2794.txt.gz) · [Maple](maple/rectangular_windows/11x14x31_rank2794_tensor.mpl.gz) |
| ⟨11,15,32⟩ | **3040** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/11x15x32_m3040_Q.json.gz) · [TXT](../schemes/rectangular_windows/11x15x32_3040.txt.gz) · [Maple](maple/rectangular_windows/11x15x32_rank3040_tensor.mpl.gz) |
| ⟨12,13,28⟩ | **2520** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/12x13x28_m2520_Q.json.gz) · [TXT](../schemes/rectangular_windows/12x13x28_2520.txt.gz) · [Maple](maple/rectangular_windows/12x13x28_rank2520_tensor.mpl.gz) |
| ⟨12,13,29⟩ | **2644** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/12x13x29_m2644_Q.json.gz) · [TXT](../schemes/rectangular_windows/12x13x29_2644.txt.gz) · [Maple](maple/rectangular_windows/12x13x29_rank2644_tensor.mpl.gz) |
| ⟨12,13,30⟩ | **2700** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/12x13x30_m2700_Q.json.gz) · [TXT](../schemes/rectangular_windows/12x13x30_2700.txt.gz) · [Maple](maple/rectangular_windows/12x13x30_rank2700_tensor.mpl.gz) |
| ⟨12,14,30⟩ | **2895** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/12x14x30_m2895_Q.json.gz) · [TXT](../schemes/rectangular_windows/12x14x30_2895.txt.gz) · [Maple](maple/rectangular_windows/12x14x30_rank2895_tensor.mpl.gz) |
| ⟨13,13,29⟩ | **2850** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/13x13x29_m2850_Q.json.gz) · [TXT](../schemes/rectangular_windows/13x13x29_2850.txt.gz) · [Maple](maple/rectangular_windows/13x13x29_rank2850_tensor.mpl.gz) |
| ⟨13,13,30⟩ | **2910** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/13x13x30_m2910_Q.json.gz) · [TXT](../schemes/rectangular_windows/13x13x30_2910.txt.gz) · [Maple](maple/rectangular_windows/13x13x30_rank2910_tensor.mpl.gz) |
| ⟨13,13,31⟩ | **3044** | Q | rectangular windows with a column correction | [JSON](../schemes/rectangular_windows/13x13x31_m3044_Q.json.gz) · [TXT](../schemes/rectangular_windows/13x13x31_3044.txt.gz) · [Maple](maple/rectangular_windows/13x13x31_rank3044_tensor.mpl.gz) |
| ⟨13,14,30⟩ | **3120** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/13x14x30_m3120_Q.json.gz) · [TXT](../schemes/rectangular_windows/13x14x30_3120.txt.gz) · [Maple](maple/rectangular_windows/13x14x30_rank3120_tensor.mpl.gz) |
| ⟨13,15,32⟩ | **3552** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/13x15x32_m3552_Q.json.gz) · [TXT](../schemes/rectangular_windows/13x15x32_3552.txt.gz) · [Maple](maple/rectangular_windows/13x15x32_rank3552_tensor.mpl.gz) |
| ⟨14,15,32⟩ | **3808** | Q | rectangular windows | [JSON](../schemes/rectangular_windows/14x15x32_m3808_Q.json.gz) · [TXT](../schemes/rectangular_windows/14x15x32_3808.txt.gz) · [Maple](maple/rectangular_windows/14x15x32_rank3808_tensor.mpl.gz) |

## Cyclic windows

[Construction notes](../construction/cyclic_windows/README.md)

| Format | Products | Class | Method | Coefficients |
|---|---:|---|---|---|
| ⟨7,7,17⟩ | **538** | Q | cyclic windows with a column correction | [JSON](../schemes/cyclic_windows/7x7x17_m538_Q.json.gz) · [TXT](../schemes/cyclic_windows/7x7x17_538.txt.gz) · [Maple](maple/cyclic_windows/7x7x17_rank538_tensor.mpl.gz) |
| ⟨7,7,18⟩ | **558** | Q | cyclic windows | [JSON](../schemes/cyclic_windows/7x7x18_m558_Q.json.gz) · [TXT](../schemes/cyclic_windows/7x7x18_558.txt.gz) · [Maple](maple/cyclic_windows/7x7x18_rank558_tensor.mpl.gz) |
| ⟨7,7,19⟩ | **600** | Q | cyclic windows with a column correction | [JSON](../schemes/cyclic_windows/7x7x19_m600_Q.json.gz) · [TXT](../schemes/cyclic_windows/7x7x19_600.txt.gz) · [Maple](maple/cyclic_windows/7x7x19_rank600_tensor.mpl.gz) |
| ⟨7,7,20⟩ | **620** | Q | cyclic windows | [JSON](../schemes/cyclic_windows/7x7x20_m620_Q.json.gz) · [TXT](../schemes/cyclic_windows/7x7x20_620.txt.gz) · [Maple](maple/cyclic_windows/7x7x20_rank620_tensor.mpl.gz) |
| ⟨7,7,21⟩ | **662** | Q | cyclic windows with a column correction | [JSON](../schemes/cyclic_windows/7x7x21_m662_Q.json.gz) · [TXT](../schemes/cyclic_windows/7x7x21_662.txt.gz) · [Maple](maple/cyclic_windows/7x7x21_rank662_tensor.mpl.gz) |
| ⟨7,7,22⟩ | **682** | Q | cyclic windows | [JSON](../schemes/cyclic_windows/7x7x22_m682_Q.json.gz) · [TXT](../schemes/cyclic_windows/7x7x22_682.txt.gz) · [Maple](maple/cyclic_windows/7x7x22_rank682_tensor.mpl.gz) |
| ⟨7,7,23⟩ | **724** | Q | cyclic windows with a column correction | [JSON](../schemes/cyclic_windows/7x7x23_m724_Q.json.gz) · [TXT](../schemes/cyclic_windows/7x7x23_724.txt.gz) · [Maple](maple/cyclic_windows/7x7x23_rank724_tensor.mpl.gz) |
| ⟨7,7,24⟩ | **744** | Q | cyclic windows | [JSON](../schemes/cyclic_windows/7x7x24_m744_Q.json.gz) · [TXT](../schemes/cyclic_windows/7x7x24_744.txt.gz) · [Maple](maple/cyclic_windows/7x7x24_rank744_tensor.mpl.gz) |
| ⟨7,7,25⟩ | **786** | Q | cyclic windows with a column correction | [JSON](../schemes/cyclic_windows/7x7x25_m786_Q.json.gz) · [TXT](../schemes/cyclic_windows/7x7x25_786.txt.gz) · [Maple](maple/cyclic_windows/7x7x25_rank786_tensor.mpl.gz) |
| ⟨7,7,26⟩ | **806** | Q | cyclic windows | [JSON](../schemes/cyclic_windows/7x7x26_m806_Q.json.gz) · [TXT](../schemes/cyclic_windows/7x7x26_806.txt.gz) · [Maple](maple/cyclic_windows/7x7x26_rank806_tensor.mpl.gz) |
| ⟨7,7,27⟩ | **848** | Q | cyclic windows with a column correction | [JSON](../schemes/cyclic_windows/7x7x27_m848_Q.json.gz) · [TXT](../schemes/cyclic_windows/7x7x27_848.txt.gz) · [Maple](maple/cyclic_windows/7x7x27_rank848_tensor.mpl.gz) |
| ⟨7,7,28⟩ | **868** | Q | cyclic windows | [JSON](../schemes/cyclic_windows/7x7x28_m868_Q.json.gz) · [TXT](../schemes/cyclic_windows/7x7x28_868.txt.gz) · [Maple](maple/cyclic_windows/7x7x28_rank868_tensor.mpl.gz) |
| ⟨7,7,29⟩ | **910** | Q | cyclic windows with a column correction | [JSON](../schemes/cyclic_windows/7x7x29_m910_Q.json.gz) · [TXT](../schemes/cyclic_windows/7x7x29_910.txt.gz) · [Maple](maple/cyclic_windows/7x7x29_rank910_tensor.mpl.gz) |
| ⟨7,7,30⟩ | **930** | Q | cyclic windows | [JSON](../schemes/cyclic_windows/7x7x30_m930_Q.json.gz) · [TXT](../schemes/cyclic_windows/7x7x30_930.txt.gz) · [Maple](maple/cyclic_windows/7x7x30_rank930_tensor.mpl.gz) |
| ⟨7,7,31⟩ | **972** | Q | cyclic windows with a column correction | [JSON](../schemes/cyclic_windows/7x7x31_m972_Q.json.gz) · [TXT](../schemes/cyclic_windows/7x7x31_972.txt.gz) · [Maple](maple/cyclic_windows/7x7x31_rank972_tensor.mpl.gz) |
| ⟨7,7,32⟩ | **992** | Q | cyclic windows | [JSON](../schemes/cyclic_windows/7x7x32_m992_Q.json.gz) · [TXT](../schemes/cyclic_windows/7x7x32_992.txt.gz) · [Maple](maple/cyclic_windows/7x7x32_rank992_tensor.mpl.gz) |
| ⟨7,14,17⟩ | **1076** | Q | sum with cyclic windows | [JSON](../schemes/cyclic_windows/7x14x17_m1076_Q.json.gz) · [TXT](../schemes/cyclic_windows/7x14x17_1076.txt.gz) · [Maple](maple/cyclic_windows/7x14x17_rank1076_tensor.mpl.gz) |
| ⟨7,14,18⟩ | **1116** | Q | sum with cyclic windows | [JSON](../schemes/cyclic_windows/7x14x18_m1116_Q.json.gz) · [TXT](../schemes/cyclic_windows/7x14x18_1116.txt.gz) · [Maple](maple/cyclic_windows/7x14x18_rank1116_tensor.mpl.gz) |
| ⟨7,14,19⟩ | **1200** | Q | sum with cyclic windows | [JSON](../schemes/cyclic_windows/7x14x19_m1200_Q.json.gz) · [TXT](../schemes/cyclic_windows/7x14x19_1200.txt.gz) · [Maple](maple/cyclic_windows/7x14x19_rank1200_tensor.mpl.gz) |
| ⟨7,14,20⟩ | **1240** | Q | sum with cyclic windows | [JSON](../schemes/cyclic_windows/7x14x20_m1240_Q.json.gz) · [TXT](../schemes/cyclic_windows/7x14x20_1240.txt.gz) · [Maple](maple/cyclic_windows/7x14x20_rank1240_tensor.mpl.gz) |
| ⟨7,14,22⟩ | **1364** | Q | sum with cyclic windows | [JSON](../schemes/cyclic_windows/7x14x22_m1364_Q.json.gz) · [TXT](../schemes/cyclic_windows/7x14x22_1364.txt.gz) · [Maple](maple/cyclic_windows/7x14x22_rank1364_tensor.mpl.gz) |
| ⟨7,14,26⟩ | **1612** | Q | sum with cyclic windows | [JSON](../schemes/cyclic_windows/7x14x26_m1612_Q.json.gz) · [TXT](../schemes/cyclic_windows/7x14x26_1612.txt.gz) · [Maple](maple/cyclic_windows/7x14x26_rank1612_tensor.mpl.gz) |
| ⟨7,15,17⟩ | **1154** | Q | sum with cyclic windows | [JSON](../schemes/cyclic_windows/7x15x17_m1154_Q.json.gz) · [TXT](../schemes/cyclic_windows/7x15x17_1154.txt.gz) · [Maple](maple/cyclic_windows/7x15x17_rank1154_tensor.mpl.gz) |
| ⟨7,22,32⟩ | **3008** | Q | sum with cyclic windows | [JSON](../schemes/cyclic_windows/7x22x32_m3008_Q.json.gz) · [TXT](../schemes/cyclic_windows/7x22x32_3008.txt.gz) · [Maple](maple/cyclic_windows/7x22x32_rank3008_tensor.mpl.gz) |

## Output directions and aggregation

[Construction notes](../construction/frames/README.md)

| Format | Products | Class | Method | Coefficients |
|---|---:|---|---|---|
| ⟨2,17,29⟩ | **703** | Q | sum of rectangular blocks | [JSON](../schemes/frames/2x17x29_m703_Q.json.gz) · [TXT](../schemes/frames/2x17x29_703.txt.gz) · [Maple](maple/frames/2x17x29_rank703_tensor.mpl.gz) |
| ⟨2,21,29⟩ | **863** | Q | sum of rectangular blocks | [JSON](../schemes/frames/2x21x29_m863_Q.json.gz) · [TXT](../schemes/frames/2x21x29_863.txt.gz) · [Maple](maple/frames/2x21x29_rank863_tensor.mpl.gz) |
| ⟨3,8,14⟩ | **250** | Q | sum of aligned blocks | [JSON](../schemes/frames/3x8x14_m250_Q.json.gz) · [TXT](../schemes/frames/3x8x14_250.txt.gz) · [Maple](maple/frames/3x8x14_rank250_tensor.mpl.gz) |
| ⟨3,22,24⟩ | **1104** | ZT | sum of aligned blocks | [JSON](../schemes/frames/3x22x24_m1104_ZT.json.gz) · [TXT](../schemes/frames/3x22x24_1104.txt.gz) · [Maple](maple/frames/3x22x24_rank1104_tensor.mpl.gz) |
| ⟨3,24,26⟩ | **1318** | Q | sum of aligned blocks | [JSON](../schemes/frames/3x24x26_m1318_Q.json.gz) · [TXT](../schemes/frames/3x24x26_1318.txt.gz) · [Maple](maple/frames/3x24x26_rank1318_tensor.mpl.gz) |
| ⟨4,20,21⟩ | **1077** | Z | aligned output groups | [JSON](../schemes/frames/4x20x21_m1077_Z.json.gz) · [TXT](../schemes/frames/4x20x21_1077.txt.gz) · [Maple](maple/frames/4x20x21_rank1077_tensor.mpl.gz) |
| ⟨4,20,25⟩ | **1265** | Q | aligned output groups | [JSON](../schemes/frames/4x20x25_m1265_Q.json.gz) · [TXT](../schemes/frames/4x20x25_1265.txt.gz) · [Maple](maple/frames/4x20x25_rank1265_tensor.mpl.gz) |
| ⟨4,20,28⟩ | **1409** | Q | aligned output groups | [JSON](../schemes/frames/4x20x28_m1409_Q.json.gz) · [TXT](../schemes/frames/4x20x28_1409.txt.gz) · [Maple](maple/frames/4x20x28_rank1409_tensor.mpl.gz) |
| ⟨5,10,19⟩ | **644** | Q | aligned output groups | [JSON](../schemes/frames/5x10x19_m644_Q.json.gz) · [TXT](../schemes/frames/5x10x19_644.txt.gz) · [Maple](maple/frames/5x10x19_rank644_tensor.mpl.gz) |
| ⟨5,10,20⟩ | **678** | Q | aligned output groups | [JSON](../schemes/frames/5x10x20_m678_Q.json.gz) · [TXT](../schemes/frames/5x10x20_678.txt.gz) · [Maple](maple/frames/5x10x20_rank678_tensor.mpl.gz) |
| ⟨5,10,21⟩ | **709** | Q | aligned output groups | [JSON](../schemes/frames/5x10x21_m709_Q.json.gz) · [TXT](../schemes/frames/5x10x21_709.txt.gz) · [Maple](maple/frames/5x10x21_rank709_tensor.mpl.gz) |
| ⟨5,11,16⟩ | **604** | Q | aligned output groups | [JSON](../schemes/frames/5x11x16_m604_Q.json.gz) · [TXT](../schemes/frames/5x11x16_604.txt.gz) · [Maple](maple/frames/5x11x16_rank604_tensor.mpl.gz) |
| ⟨5,13,19⟩ | **829** | Q | aligned output groups | [JSON](../schemes/frames/5x13x19_m829_Q.json.gz) · [TXT](../schemes/frames/5x13x19_829.txt.gz) · [Maple](maple/frames/5x13x19_rank829_tensor.mpl.gz) |
| ⟨5,13,22⟩ | **955** | Q | aligned output groups | [JSON](../schemes/frames/5x13x22_m955_Q.json.gz) · [TXT](../schemes/frames/5x13x22_955.txt.gz) · [Maple](maple/frames/5x13x22_rank955_tensor.mpl.gz) |
| ⟨5,13,23⟩ | **992** | Q | aligned output groups | [JSON](../schemes/frames/5x13x23_m992_Q.json.gz) · [TXT](../schemes/frames/5x13x23_992.txt.gz) · [Maple](maple/frames/5x13x23_rank992_tensor.mpl.gz) |
| ⟨5,13,24⟩ | **1020** | Q | aligned output groups | [JSON](../schemes/frames/5x13x24_m1020_Q.json.gz) · [TXT](../schemes/frames/5x13x24_1020.txt.gz) · [Maple](maple/frames/5x13x24_rank1020_tensor.mpl.gz) |
| ⟨5,13,25⟩ | **1080** | Q | aligned output groups | [JSON](../schemes/frames/5x13x25_m1080_Q.json.gz) · [TXT](../schemes/frames/5x13x25_1080.txt.gz) · [Maple](maple/frames/5x13x25_rank1080_tensor.mpl.gz) |
| ⟨5,14,19⟩ | **887** | Q | aligned output groups | [JSON](../schemes/frames/5x14x19_m887_Q.json.gz) · [TXT](../schemes/frames/5x14x19_887.txt.gz) · [Maple](maple/frames/5x14x19_rank887_tensor.mpl.gz) |
| ⟨5,14,22⟩ | **1024** | Q | aligned output groups | [JSON](../schemes/frames/5x14x22_m1024_Q.json.gz) · [TXT](../schemes/frames/5x14x22_1024.txt.gz) · [Maple](maple/frames/5x14x22_rank1024_tensor.mpl.gz) |
| ⟨5,16,29⟩ | **1497** | Q | aligned output groups | [JSON](../schemes/frames/5x16x29_m1497_Q.json.gz) · [TXT](../schemes/frames/5x16x29_1497.txt.gz) · [Maple](maple/frames/5x16x29_rank1497_tensor.mpl.gz) |
| ⟨5,17,21⟩ | **1176** | Q | aligned output groups | [JSON](../schemes/frames/5x17x21_m1176_Q.json.gz) · [TXT](../schemes/frames/5x17x21_1176.txt.gz) · [Maple](maple/frames/5x17x21_rank1176_tensor.mpl.gz) |
| ⟨5,17,24⟩ | **1326** | Q | aligned output groups | [JSON](../schemes/frames/5x17x24_m1326_Q.json.gz) · [TXT](../schemes/frames/5x17x24_1326.txt.gz) · [Maple](maple/frames/5x17x24_rank1326_tensor.mpl.gz) |
| ⟨5,17,27⟩ | **1505** | Q | aligned output groups | [JSON](../schemes/frames/5x17x27_m1505_Q.json.gz) · [TXT](../schemes/frames/5x17x27_1505.txt.gz) · [Maple](maple/frames/5x17x27_rank1505_tensor.mpl.gz) |
| ⟨5,17,28⟩ | **1547** | Q | aligned output groups | [JSON](../schemes/frames/5x17x28_m1547_Q.json.gz) · [TXT](../schemes/frames/5x17x28_1547.txt.gz) · [Maple](maple/frames/5x17x28_rank1547_tensor.mpl.gz) |
| ⟨5,17,32⟩ | **1763** | Q | aligned output groups | [JSON](../schemes/frames/5x17x32_m1763_Q.json.gz) · [TXT](../schemes/frames/5x17x32_1763.txt.gz) · [Maple](maple/frames/5x17x32_rank1763_tensor.mpl.gz) |
| ⟨5,18,31⟩ | **1790** | Q | aligned output groups | [JSON](../schemes/frames/5x18x31_m1790_Q.json.gz) · [TXT](../schemes/frames/5x18x31_1790.txt.gz) · [Maple](maple/frames/5x18x31_rank1790_tensor.mpl.gz) |
| ⟨5,19,19⟩ | **1191** | Q | aligned output groups | [JSON](../schemes/frames/5x19x19_m1191_Q.json.gz) · [TXT](../schemes/frames/5x19x19_1191.txt.gz) · [Maple](maple/frames/5x19x19_rank1191_tensor.mpl.gz) |
| ⟨5,19,25⟩ | **1553** | Q | aligned output groups | [JSON](../schemes/frames/5x19x25_m1553_Q.json.gz) · [TXT](../schemes/frames/5x19x25_1553.txt.gz) · [Maple](maple/frames/5x19x25_rank1553_tensor.mpl.gz) |
| ⟨5,19,31⟩ | **1906** | Q | aligned output groups | [JSON](../schemes/frames/5x19x31_m1906_Q.json.gz) · [TXT](../schemes/frames/5x19x31_1906.txt.gz) · [Maple](maple/frames/5x19x31_rank1906_tensor.mpl.gz) |
| ⟨5,20,25⟩ | **1615** | Q | aligned output groups | [JSON](../schemes/frames/5x20x25_m1615_Q.json.gz) · [TXT](../schemes/frames/5x20x25_1615.txt.gz) · [Maple](maple/frames/5x20x25_rank1615_tensor.mpl.gz) |
| ⟨5,20,29⟩ | **1863** | Q | aligned output groups | [JSON](../schemes/frames/5x20x29_m1863_Q.json.gz) · [TXT](../schemes/frames/5x20x29_1863.txt.gz) · [Maple](maple/frames/5x20x29_rank1863_tensor.mpl.gz) |
| ⟨5,20,31⟩ | **1998** | Q | aligned output groups | [JSON](../schemes/frames/5x20x31_m1998_Q.json.gz) · [TXT](../schemes/frames/5x20x31_1998.txt.gz) · [Maple](maple/frames/5x20x31_rank1998_tensor.mpl.gz) |
| ⟨5,21,25⟩ | **1699** | Q | aligned output groups | [JSON](../schemes/frames/5x21x25_m1699_Q.json.gz) · [TXT](../schemes/frames/5x21x25_1699.txt.gz) · [Maple](maple/frames/5x21x25_rank1699_tensor.mpl.gz) |
| ⟨5,21,28⟩ | **1888** | Q | aligned output groups | [JSON](../schemes/frames/5x21x28_m1888_Q.json.gz) · [TXT](../schemes/frames/5x21x28_1888.txt.gz) · [Maple](maple/frames/5x21x28_rank1888_tensor.mpl.gz) |
| ⟨5,22,25⟩ | **1782** | Q | aligned output groups | [JSON](../schemes/frames/5x22x25_m1782_Q.json.gz) · [TXT](../schemes/frames/5x22x25_1782.txt.gz) · [Maple](maple/frames/5x22x25_rank1782_tensor.mpl.gz) |
| ⟨5,23,25⟩ | **1851** | Q | aligned output groups | [JSON](../schemes/frames/5x23x25_m1851_Q.json.gz) · [TXT](../schemes/frames/5x23x25_1851.txt.gz) · [Maple](maple/frames/5x23x25_rank1851_tensor.mpl.gz) |
| ⟨5,24,26⟩ | **2002** | Q | sum of aligned blocks | [JSON](../schemes/frames/5x24x26_m2002_Q.json.gz) · [TXT](../schemes/frames/5x24x26_2002.txt.gz) · [Maple](maple/frames/5x24x26_rank2002_tensor.mpl.gz) |
| ⟨5,24,29⟩ | **2211** | Q | aligned output groups | [JSON](../schemes/frames/5x24x29_m2211_Q.json.gz) · [TXT](../schemes/frames/5x24x29_2211.txt.gz) · [Maple](maple/frames/5x24x29_rank2211_tensor.mpl.gz) |
| ⟨5,25,27⟩ | **2175** | Q | aligned output groups | [JSON](../schemes/frames/5x25x27_m2175_Q.json.gz) · [TXT](../schemes/frames/5x25x27_2175.txt.gz) · [Maple](maple/frames/5x25x27_rank2175_tensor.mpl.gz) |
| ⟨5,26,28⟩ | **2322** | Q | aligned output groups | [JSON](../schemes/frames/5x26x28_m2322_Q.json.gz) · [TXT](../schemes/frames/5x26x28_2322.txt.gz) · [Maple](maple/frames/5x26x28_rank2322_tensor.mpl.gz) |
| ⟨5,26,32⟩ | **2655** | Q | aligned output groups | [JSON](../schemes/frames/5x26x32_m2655_Q.json.gz) · [TXT](../schemes/frames/5x26x32_2655.txt.gz) · [Maple](maple/frames/5x26x32_rank2655_tensor.mpl.gz) |
| ⟨5,27,31⟩ | **2682** | Q | aligned output groups | [JSON](../schemes/frames/5x27x31_m2682_Q.json.gz) · [TXT](../schemes/frames/5x27x31_2682.txt.gz) · [Maple](maple/frames/5x27x31_rank2682_tensor.mpl.gz) |
| ⟨5,29,32⟩ | **2937** | Q | aligned output groups | [JSON](../schemes/frames/5x29x32_m2937_Q.json.gz) · [TXT](../schemes/frames/5x29x32_2937.txt.gz) · [Maple](maple/frames/5x29x32_rank2937_tensor.mpl.gz) |
| ⟨5,30,31⟩ | **2942** | Q | aligned output groups | [JSON](../schemes/frames/5x30x31_m2942_Q.json.gz) · [TXT](../schemes/frames/5x30x31_2942.txt.gz) · [Maple](maple/frames/5x30x31_rank2942_tensor.mpl.gz) |
| ⟨5,31,31⟩ | **3061** | Q | aligned output groups | [JSON](../schemes/frames/5x31x31_m3061_Q.json.gz) · [TXT](../schemes/frames/5x31x31_3061.txt.gz) · [Maple](maple/frames/5x31x31_rank3061_tensor.mpl.gz) |
| ⟨6,10,21⟩ | **799** | Q | aligned output groups | [JSON](../schemes/frames/6x10x21_m799_Q.json.gz) · [TXT](../schemes/frames/6x10x21_799.txt.gz) · [Maple](maple/frames/6x10x21_rank799_tensor.mpl.gz) |
| ⟨6,12,26⟩ | **1137** | Q | aligned output groups | [JSON](../schemes/frames/6x12x26_m1137_Q.json.gz) · [TXT](../schemes/frames/6x12x26_1137.txt.gz) · [Maple](maple/frames/6x12x26_rank1137_tensor.mpl.gz) |
| ⟨6,13,19⟩ | **938** | Q | aligned output groups | [JSON](../schemes/frames/6x13x19_m938_Q.json.gz) · [TXT](../schemes/frames/6x13x19_938.txt.gz) · [Maple](maple/frames/6x13x19_rank938_tensor.mpl.gz) |
| ⟨6,13,20⟩ | **980** | Q | aligned output groups | [JSON](../schemes/frames/6x13x20_m980_Q.json.gz) · [TXT](../schemes/frames/6x13x20_980.txt.gz) · [Maple](maple/frames/6x13x20_rank980_tensor.mpl.gz) |
| ⟨6,13,23⟩ | **1112** | Q | aligned output groups | [JSON](../schemes/frames/6x13x23_m1112_Q.json.gz) · [TXT](../schemes/frames/6x13x23_1112.txt.gz) · [Maple](maple/frames/6x13x23_rank1112_tensor.mpl.gz) |
| ⟨6,13,24⟩ | **1134** | Q | aligned output groups | [JSON](../schemes/frames/6x13x24_m1134_Q.json.gz) · [TXT](../schemes/frames/6x13x24_1134.txt.gz) · [Maple](maple/frames/6x13x24_rank1134_tensor.mpl.gz) |
| ⟨6,13,26⟩ | **1254** | Q | sum of rectangular blocks | [JSON](../schemes/frames/6x13x26_m1254_Q.json.gz) · [TXT](../schemes/frames/6x13x26_1254.txt.gz) · [Maple](maple/frames/6x13x26_rank1254_tensor.mpl.gz) |
| ⟨6,13,27⟩ | **1308** | Q | sum of rectangular blocks | [JSON](../schemes/frames/6x13x27_m1308_Q.json.gz) · [TXT](../schemes/frames/6x13x27_1308.txt.gz) · [Maple](maple/frames/6x13x27_rank1308_tensor.mpl.gz) |
| ⟨6,14,19⟩ | **1006** | Q | aligned output groups | [JSON](../schemes/frames/6x14x19_m1006_Q.json.gz) · [TXT](../schemes/frames/6x14x19_1006.txt.gz) · [Maple](maple/frames/6x14x19_rank1006_tensor.mpl.gz) |
| ⟨6,16,25⟩ | **1455** | Q | aligned output groups | [JSON](../schemes/frames/6x16x25_m1455_Q.json.gz) · [TXT](../schemes/frames/6x16x25_1455.txt.gz) · [Maple](maple/frames/6x16x25_rank1455_tensor.mpl.gz) |
| ⟨6,16,29⟩ | **1680** | Q | aligned output groups | [JSON](../schemes/frames/6x16x29_m1680_Q.json.gz) · [TXT](../schemes/frames/6x16x29_1680.txt.gz) · [Maple](maple/frames/6x16x29_rank1680_tensor.mpl.gz) |
| ⟨6,17,22⟩ | **1400** | Q | aligned output groups | [JSON](../schemes/frames/6x17x22_m1400_Q.json.gz) · [TXT](../schemes/frames/6x17x22_1400.txt.gz) · [Maple](maple/frames/6x17x22_rank1400_tensor.mpl.gz) |
| ⟨6,22,32⟩ | **2527** | Q | aligned output groups | [JSON](../schemes/frames/6x22x32_m2527_Q.json.gz) · [TXT](../schemes/frames/6x22x32_2527.txt.gz) · [Maple](maple/frames/6x22x32_rank2527_tensor.mpl.gz) |
| ⟨6,26,32⟩ | **2976** | Z | aligned output groups | [JSON](../schemes/frames/6x26x32_m2976_Z.json.gz) · [TXT](../schemes/frames/6x26x32_2976.txt.gz) · [Maple](maple/frames/6x26x32_rank2976_tensor.mpl.gz) |
| ⟨6,27,28⟩ | **2720** | Z | aligned output groups | [JSON](../schemes/frames/6x27x28_m2720_Z.json.gz) · [TXT](../schemes/frames/6x27x28_2720.txt.gz) · [Maple](maple/frames/6x27x28_rank2720_tensor.mpl.gz) |
| ⟨6,29,31⟩ | **3211** | Q | aligned output groups | [JSON](../schemes/frames/6x29x31_m3211_Q.json.gz) · [TXT](../schemes/frames/6x29x31_3211.txt.gz) · [Maple](maple/frames/6x29x31_rank3211_tensor.mpl.gz) |
| ⟨6,29,32⟩ | **3273** | Q | aligned output groups | [JSON](../schemes/frames/6x29x32_m3273_Q.json.gz) · [TXT](../schemes/frames/6x29x32_3273.txt.gz) · [Maple](maple/frames/6x29x32_rank3273_tensor.mpl.gz) |
| ⟨6,30,32⟩ | **3383** | Q | aligned output groups | [JSON](../schemes/frames/6x30x32_m3383_Q.json.gz) · [TXT](../schemes/frames/6x30x32_3383.txt.gz) · [Maple](maple/frames/6x30x32_rank3383_tensor.mpl.gz) |
| ⟨7,9,14⟩ | **590** | Q | matched output directions | [JSON](../schemes/frames/7x9x14_m590_Q.json.gz) · [TXT](../schemes/frames/7x9x14_590.txt.gz) · [Maple](maple/frames/7x9x14_rank590_tensor.mpl.gz) |
| ⟨7,10,18⟩ | **811** | Q | aligned output groups | [JSON](../schemes/frames/7x10x18_m811_Q.json.gz) · [TXT](../schemes/frames/7x10x18_811.txt.gz) · [Maple](maple/frames/7x10x18_rank811_tensor.mpl.gz) |
| ⟨7,10,19⟩ | **868** | Q | aligned output groups | [JSON](../schemes/frames/7x10x19_m868_Q.json.gz) · [TXT](../schemes/frames/7x10x19_868.txt.gz) · [Maple](maple/frames/7x10x19_rank868_tensor.mpl.gz) |
| ⟨7,12,25⟩ | **1318** | Q | aligned output groups | [JSON](../schemes/frames/7x12x25_m1318_Q.json.gz) · [TXT](../schemes/frames/7x12x25_1318.txt.gz) · [Maple](maple/frames/7x12x25_rank1318_tensor.mpl.gz) |
| ⟨7,13,13⟩ | **787** | Q | aligned output groups | [JSON](../schemes/frames/7x13x13_m787_Q.json.gz) · [TXT](../schemes/frames/7x13x13_787.txt.gz) · [Maple](maple/frames/7x13x13_rank787_tensor.mpl.gz) |
| ⟨7,13,14⟩ | **840** | Q | aligned output groups | [JSON](../schemes/frames/7x13x14_m840_Q.json.gz) · [TXT](../schemes/frames/7x13x14_840.txt.gz) · [Maple](maple/frames/7x13x14_rank840_tensor.mpl.gz) |
| ⟨7,13,19⟩ | **1126** | Q | aligned output groups | [JSON](../schemes/frames/7x13x19_m1126_Q.json.gz) · [TXT](../schemes/frames/7x13x19_1126.txt.gz) · [Maple](maple/frames/7x13x19_rank1126_tensor.mpl.gz) |
| ⟨7,13,24⟩ | **1374** | Q | aligned output groups | [JSON](../schemes/frames/7x13x24_m1374_Q.json.gz) · [TXT](../schemes/frames/7x13x24_1374.txt.gz) · [Maple](maple/frames/7x13x24_rank1374_tensor.mpl.gz) |
| ⟨7,14,14⟩ | **903** | Q | aligned output groups | [JSON](../schemes/frames/7x14x14_m903_Q.json.gz) · [TXT](../schemes/frames/7x14x14_903.txt.gz) · [Maple](maple/frames/7x14x14_rank903_tensor.mpl.gz) |
| ⟨7,16,26⟩ | **1823** | Q | aligned output groups | [JSON](../schemes/frames/7x16x26_m1823_Q.json.gz) · [TXT](../schemes/frames/7x16x26_1823.txt.gz) · [Maple](maple/frames/7x16x26_rank1823_tensor.mpl.gz) |
| ⟨7,17,22⟩ | **1672** | Q | aligned output groups | [JSON](../schemes/frames/7x17x22_m1672_Q.json.gz) · [TXT](../schemes/frames/7x17x22_1672.txt.gz) · [Maple](maple/frames/7x17x22_rank1672_tensor.mpl.gz) |
| ⟨7,25,32⟩ | **3421** | Q | sum of rectangular blocks | [JSON](../schemes/frames/7x25x32_m3421_Q.json.gz) · [TXT](../schemes/frames/7x25x32_3421.txt.gz) · [Maple](maple/frames/7x25x32_rank3421_tensor.mpl.gz) |
| ⟨8,10,19⟩ | **965** | Q | aligned output groups | [JSON](../schemes/frames/8x10x19_m965_Q.json.gz) · [TXT](../schemes/frames/8x10x19_965.txt.gz) · [Maple](maple/frames/8x10x19_rank965_tensor.mpl.gz) |
| ⟨8,12,25⟩ | **1455** | Q | aligned output groups | [JSON](../schemes/frames/8x12x25_m1455_Q.json.gz) · [TXT](../schemes/frames/8x12x25_1455.txt.gz) · [Maple](maple/frames/8x12x25_rank1455_tensor.mpl.gz) |
| ⟨8,13,21⟩ | **1368** | Q | aligned output groups | [JSON](../schemes/frames/8x13x21_m1368_Q.json.gz) · [TXT](../schemes/frames/8x13x21_1368.txt.gz) · [Maple](maple/frames/8x13x21_rank1368_tensor.mpl.gz) |
| ⟨8,13,22⟩ | **1426** | Q | aligned output groups | [JSON](../schemes/frames/8x13x22_m1426_Q.json.gz) · [TXT](../schemes/frames/8x13x22_1426.txt.gz) · [Maple](maple/frames/8x13x22_rank1426_tensor.mpl.gz) |
| ⟨8,13,23⟩ | **1485** | Q | aligned output groups | [JSON](../schemes/frames/8x13x23_m1485_Q.json.gz) · [TXT](../schemes/frames/8x13x23_1485.txt.gz) · [Maple](maple/frames/8x13x23_rank1485_tensor.mpl.gz) |
| ⟨8,13,24⟩ | **1521** | Q | aligned output groups | [JSON](../schemes/frames/8x13x24_m1521_Q.json.gz) · [TXT](../schemes/frames/8x13x24_1521.txt.gz) · [Maple](maple/frames/8x13x24_rank1521_tensor.mpl.gz) |
| ⟨8,14,22⟩ | **1536** | Q | aligned output groups | [JSON](../schemes/frames/8x14x22_m1536_Q.json.gz) · [TXT](../schemes/frames/8x14x22_1536.txt.gz) · [Maple](maple/frames/8x14x22_rank1536_tensor.mpl.gz) |
| ⟨8,15,31⟩ | **2232** | Q | aligned output groups | [JSON](../schemes/frames/8x15x31_m2232_Q.json.gz) · [TXT](../schemes/frames/8x15x31_2232.txt.gz) · [Maple](maple/frames/8x15x31_rank2232_tensor.mpl.gz) |
| ⟨8,17,32⟩ | **2613** | Q | aligned output groups | [JSON](../schemes/frames/8x17x32_m2613_Q.json.gz) · [TXT](../schemes/frames/8x17x32_2613.txt.gz) · [Maple](maple/frames/8x17x32_rank2613_tensor.mpl.gz) |
| ⟨8,18,26⟩ | **2221** | Q | sum of rectangular blocks | [JSON](../schemes/frames/8x18x26_m2221_Q.json.gz) · [TXT](../schemes/frames/8x18x26_2221.txt.gz) · [Maple](maple/frames/8x18x26_rank2221_tensor.mpl.gz) |
| ⟨8,21,23⟩ | **2303** | Q | reduced block sum | [JSON](../schemes/frames/8x21x23_m2303_Q.json.gz) · [TXT](../schemes/frames/8x21x23_2303.txt.gz) · [Maple](maple/frames/8x21x23_rank2303_tensor.mpl.gz) |
| ⟨8,22,27⟩ | **2840** | Q | aligned output groups | [JSON](../schemes/frames/8x22x27_m2840_Q.json.gz) · [TXT](../schemes/frames/8x22x27_2840.txt.gz) · [Maple](maple/frames/8x22x27_rank2840_tensor.mpl.gz) |
| ⟨8,24,25⟩ | **2826** | Q | aligned output groups | [JSON](../schemes/frames/8x24x25_m2826_Q.json.gz) · [TXT](../schemes/frames/8x24x25_2826.txt.gz) · [Maple](maple/frames/8x24x25_rank2826_tensor.mpl.gz) |
| ⟨8,25,25⟩ | **2971** | Q | aligned output groups | [JSON](../schemes/frames/8x25x25_m2971_Q.json.gz) · [TXT](../schemes/frames/8x25x25_2971.txt.gz) · [Maple](maple/frames/8x25x25_rank2971_tensor.mpl.gz) |
| ⟨9,11,17⟩ | **1059** | Q | aligned output groups | [JSON](../schemes/frames/9x11x17_m1059_Q.json.gz) · [TXT](../schemes/frames/9x11x17_1059.txt.gz) · [Maple](maple/frames/9x11x17_rank1059_tensor.mpl.gz) |
| ⟨9,11,21⟩ | **1283** | Q | aligned output groups | [JSON](../schemes/frames/9x11x21_m1283_Q.json.gz) · [TXT](../schemes/frames/9x11x21_1283.txt.gz) · [Maple](maple/frames/9x11x21_rank1283_tensor.mpl.gz) |
| ⟨9,11,25⟩ | **1481** | Q | aligned output groups | [JSON](../schemes/frames/9x11x25_m1481_Q.json.gz) · [TXT](../schemes/frames/9x11x25_1481.txt.gz) · [Maple](maple/frames/9x11x25_rank1481_tensor.mpl.gz) |
| ⟨9,12,20⟩ | **1310** | Q | aligned output groups | [JSON](../schemes/frames/9x12x20_m1310_Q.json.gz) · [TXT](../schemes/frames/9x12x20_1310.txt.gz) · [Maple](maple/frames/9x12x20_rank1310_tensor.mpl.gz) |
| ⟨9,13,21⟩ | **1500** | Q | aligned output groups | [JSON](../schemes/frames/9x13x21_m1500_Q.json.gz) · [TXT](../schemes/frames/9x13x21_1500.txt.gz) · [Maple](maple/frames/9x13x21_rank1500_tensor.mpl.gz) |
| ⟨9,13,22⟩ | **1558** | Q | aligned output groups | [JSON](../schemes/frames/9x13x22_m1558_Q.json.gz) · [TXT](../schemes/frames/9x13x22_1558.txt.gz) · [Maple](maple/frames/9x13x22_rank1558_tensor.mpl.gz) |
| ⟨9,13,25⟩ | **1754** | Q | aligned output groups | [JSON](../schemes/frames/9x13x25_m1754_Q.json.gz) · [TXT](../schemes/frames/9x13x25_1754.txt.gz) · [Maple](maple/frames/9x13x25_rank1754_tensor.mpl.gz) |
| ⟨9,14,22⟩ | **1685** | Q | aligned output groups | [JSON](../schemes/frames/9x14x22_m1685_Q.json.gz) · [TXT](../schemes/frames/9x14x22_1685.txt.gz) · [Maple](maple/frames/9x14x22_rank1685_tensor.mpl.gz) |
| ⟨9,14,27⟩ | **2048** | Q | aligned output groups | [JSON](../schemes/frames/9x14x27_m2048_Q.json.gz) · [TXT](../schemes/frames/9x14x27_2048.txt.gz) · [Maple](maple/frames/9x14x27_rank2048_tensor.mpl.gz) |
| ⟨9,14,28⟩ | **2102** | Q | aligned output groups | [JSON](../schemes/frames/9x14x28_m2102_Q.json.gz) · [TXT](../schemes/frames/9x14x28_2102.txt.gz) · [Maple](maple/frames/9x14x28_rank2102_tensor.mpl.gz) |
| ⟨9,16,22⟩ | **1874** | Q | aligned output groups | [JSON](../schemes/frames/9x16x22_m1874_Q.json.gz) · [TXT](../schemes/frames/9x16x22_1874.txt.gz) · [Maple](maple/frames/9x16x22_rank1874_tensor.mpl.gz) |
| ⟨9,16,23⟩ | **1955** | Q | aligned output groups | [JSON](../schemes/frames/9x16x23_m1955_Q.json.gz) · [TXT](../schemes/frames/9x16x23_1955.txt.gz) · [Maple](maple/frames/9x16x23_rank1955_tensor.mpl.gz) |
| ⟨9,16,27⟩ | **2286** | Q | aligned output groups | [JSON](../schemes/frames/9x16x27_m2286_Q.json.gz) · [TXT](../schemes/frames/9x16x27_2286.txt.gz) · [Maple](maple/frames/9x16x27_rank2286_tensor.mpl.gz) |
| ⟨9,20,28⟩ | **2919** | Q | sum of rectangular blocks | [JSON](../schemes/frames/9x20x28_m2919_Q.json.gz) · [TXT](../schemes/frames/9x20x28_2919.txt.gz) · [Maple](maple/frames/9x20x28_rank2919_tensor.mpl.gz) |
| ⟨9,22,29⟩ | **3299** | Q | aligned output groups | [JSON](../schemes/frames/9x22x29_m3299_Q.json.gz) · [TXT](../schemes/frames/9x22x29_3299.txt.gz) · [Maple](maple/frames/9x22x29_rank3299_tensor.mpl.gz) |
| ⟨10,12,17⟩ | **1267** | Q | aligned output groups | [JSON](../schemes/frames/10x12x17_m1267_Q.json.gz) · [TXT](../schemes/frames/10x12x17_1267.txt.gz) · [Maple](maple/frames/10x12x17_rank1267_tensor.mpl.gz) |
| ⟨10,12,18⟩ | **1304** | Q | aligned output groups | [JSON](../schemes/frames/10x12x18_m1304_Q.json.gz) · [TXT](../schemes/frames/10x12x18_1304.txt.gz) · [Maple](maple/frames/10x12x18_rank1304_tensor.mpl.gz) |
| ⟨10,13,18⟩ | **1442** | Q | aligned output groups | [JSON](../schemes/frames/10x13x18_m1442_Q.json.gz) · [TXT](../schemes/frames/10x13x18_1442.txt.gz) · [Maple](maple/frames/10x13x18_rank1442_tensor.mpl.gz) |
| ⟨10,13,19⟩ | **1547** | Z | aligned output groups | [JSON](../schemes/frames/10x13x19_m1547_Z.json.gz) · [TXT](../schemes/frames/10x13x19_1547.txt.gz) · [Maple](maple/frames/10x13x19_rank1547_tensor.mpl.gz) |
| ⟨10,13,22⟩ | **1769** | Q | aligned output groups | [JSON](../schemes/frames/10x13x22_m1769_Q.json.gz) · [TXT](../schemes/frames/10x13x22_1769.txt.gz) · [Maple](maple/frames/10x13x22_rank1769_tensor.mpl.gz) |
| ⟨10,13,26⟩ | **2068** | ZT | aligned output groups | [JSON](../schemes/frames/10x13x26_m2068_ZT.json.gz) · [TXT](../schemes/frames/10x13x26_2068.txt.gz) · [Maple](maple/frames/10x13x26_rank2068_tensor.mpl.gz) |
| ⟨10,15,25⟩ | **2238** | Z | aligned output groups | [JSON](../schemes/frames/10x15x25_m2238_Z.json.gz) · [TXT](../schemes/frames/10x15x25_2238.txt.gz) · [Maple](maple/frames/10x15x25_rank2238_tensor.mpl.gz) |
| ⟨10,16,21⟩ | **2024** | Q | aligned output groups | [JSON](../schemes/frames/10x16x21_m2024_Q.json.gz) · [TXT](../schemes/frames/10x16x21_2024.txt.gz) · [Maple](maple/frames/10x16x21_rank2024_tensor.mpl.gz) |
| ⟨10,16,26⟩ | **2490** | Q | aligned output groups | [JSON](../schemes/frames/10x16x26_m2490_Q.json.gz) · [TXT](../schemes/frames/10x16x26_2490.txt.gz) · [Maple](maple/frames/10x16x26_rank2490_tensor.mpl.gz) |
| ⟨10,16,27⟩ | **2562** | Q | aligned output groups | [JSON](../schemes/frames/10x16x27_m2562_Q.json.gz) · [TXT](../schemes/frames/10x16x27_2562.txt.gz) · [Maple](maple/frames/10x16x27_rank2562_tensor.mpl.gz) |
| ⟨10,19,20⟩ | **2272** | Q | sum of rectangular blocks | [JSON](../schemes/frames/10x19x20_m2272_Q.json.gz) · [TXT](../schemes/frames/10x19x20_2272.txt.gz) · [Maple](maple/frames/10x19x20_rank2272_tensor.mpl.gz) |
| ⟨10,19,32⟩ | **3552** | ZT | aligned output groups | [JSON](../schemes/frames/10x19x32_m3552_ZT.json.gz) · [TXT](../schemes/frames/10x19x32_3552.txt.gz) · [Maple](maple/frames/10x19x32_rank3552_tensor.mpl.gz) |
| ⟨10,20,22⟩ | **2618** | ZT | sum of aligned blocks | [JSON](../schemes/frames/10x20x22_m2618_ZT.json.gz) · [TXT](../schemes/frames/10x20x22_2618.txt.gz) · [Maple](maple/frames/10x20x22_rank2618_tensor.mpl.gz) |
| ⟨10,20,27⟩ | **3161** | Z | aligned output groups | [JSON](../schemes/frames/10x20x27_m3161_Z.json.gz) · [TXT](../schemes/frames/10x20x27_3161.txt.gz) · [Maple](maple/frames/10x20x27_rank3161_tensor.mpl.gz) |
| ⟨10,21,28⟩ | **3423** | Z | aligned output groups | [JSON](../schemes/frames/10x21x28_m3423_Z.json.gz) · [TXT](../schemes/frames/10x21x28_3423.txt.gz) · [Maple](maple/frames/10x21x28_rank3423_tensor.mpl.gz) |
| ⟨10,25,29⟩ | **4214** | Z | aligned output groups | [JSON](../schemes/frames/10x25x29_m4214_Z.json.gz) · [TXT](../schemes/frames/10x25x29_4214.txt.gz) · [Maple](maple/frames/10x25x29_rank4214_tensor.mpl.gz) |
| ⟨10,25,31⟩ | **4474** | Z | aligned output groups | [JSON](../schemes/frames/10x25x31_m4474_Z.json.gz) · [TXT](../schemes/frames/10x25x31_4474.txt.gz) · [Maple](maple/frames/10x25x31_rank4474_tensor.mpl.gz) |
| ⟨10,26,28⟩ | **4224** | Z | aligned output groups | [JSON](../schemes/frames/10x26x28_m4224_Z.json.gz) · [TXT](../schemes/frames/10x26x28_4224.txt.gz) · [Maple](maple/frames/10x26x28_rank4224_tensor.mpl.gz) |
| ⟨10,26,31⟩ | **4680** | Z | aligned output groups | [JSON](../schemes/frames/10x26x31_m4680_Z.json.gz) · [TXT](../schemes/frames/10x26x31_4680.txt.gz) · [Maple](maple/frames/10x26x31_rank4680_tensor.mpl.gz) |
| ⟨10,27,28⟩ | **4366** | Z | aligned output groups | [JSON](../schemes/frames/10x27x28_m4366_Z.json.gz) · [TXT](../schemes/frames/10x27x28_4366.txt.gz) · [Maple](maple/frames/10x27x28_rank4366_tensor.mpl.gz) |
| ⟨10,31,32⟩ | **5694** | Z | aligned output groups | [JSON](../schemes/frames/10x31x32_m5694_Z.json.gz) · [TXT](../schemes/frames/10x31x32_5694.txt.gz) · [Maple](maple/frames/10x31x32_rank5694_tensor.mpl.gz) |
| ⟨11,13,13⟩ | **1192** | Q | aligned output groups | [JSON](../schemes/frames/11x13x13_m1192_Q.json.gz) · [TXT](../schemes/frames/11x13x13_1192.txt.gz) · [Maple](maple/frames/11x13x13_rank1192_tensor.mpl.gz) |
| ⟨11,13,17⟩ | **1496** | Q | aligned output groups | [JSON](../schemes/frames/11x13x17_m1496_Q.json.gz) · [TXT](../schemes/frames/11x13x17_1496.txt.gz) · [Maple](maple/frames/11x13x17_rank1496_tensor.mpl.gz) |
| ⟨11,13,18⟩ | **1550** | Q | aligned output groups | [JSON](../schemes/frames/11x13x18_m1550_Q.json.gz) · [TXT](../schemes/frames/11x13x18_1550.txt.gz) · [Maple](maple/frames/11x13x18_rank1550_tensor.mpl.gz) |
| ⟨11,13,19⟩ | **1671** | Q | aligned output groups | [JSON](../schemes/frames/11x13x19_m1671_Q.json.gz) · [TXT](../schemes/frames/11x13x19_1671.txt.gz) · [Maple](maple/frames/11x13x19_rank1671_tensor.mpl.gz) |
| ⟨11,13,21⟩ | **1830** | Q | aligned output groups | [JSON](../schemes/frames/11x13x21_m1830_Q.json.gz) · [TXT](../schemes/frames/11x13x21_1830.txt.gz) · [Maple](maple/frames/11x13x21_rank1830_tensor.mpl.gz) |
| ⟨11,13,22⟩ | **1940** | Q | aligned output groups | [JSON](../schemes/frames/11x13x22_m1940_Q.json.gz) · [TXT](../schemes/frames/11x13x22_1940.txt.gz) · [Maple](maple/frames/11x13x22_rank1940_tensor.mpl.gz) |
| ⟨11,13,27⟩ | **2322** | Q | aligned output groups | [JSON](../schemes/frames/11x13x27_m2322_Q.json.gz) · [TXT](../schemes/frames/11x13x27_2322.txt.gz) · [Maple](maple/frames/11x13x27_rank2322_tensor.mpl.gz) |
| ⟨11,16,18⟩ | **1875** | Q | aligned output groups | [JSON](../schemes/frames/11x16x18_m1875_Q.json.gz) · [TXT](../schemes/frames/11x16x18_1875.txt.gz) · [Maple](maple/frames/11x16x18_rank1875_tensor.mpl.gz) |
| ⟨11,16,22⟩ | **2322** | Q | aligned output groups | [JSON](../schemes/frames/11x16x22_m2322_Q.json.gz) · [TXT](../schemes/frames/11x16x22_2322.txt.gz) · [Maple](maple/frames/11x16x22_rank2322_tensor.mpl.gz) |
| ⟨11,16,27⟩ | **2738** | Q | aligned output groups | [JSON](../schemes/frames/11x16x27_m2738_Q.json.gz) · [TXT](../schemes/frames/11x16x27_2738.txt.gz) · [Maple](maple/frames/11x16x27_rank2738_tensor.mpl.gz) |
| ⟨11,16,30⟩ | **3049** | Q | aligned output groups | [JSON](../schemes/frames/11x16x30_m3049_Q.json.gz) · [TXT](../schemes/frames/11x16x30_3049.txt.gz) · [Maple](maple/frames/11x16x30_rank3049_tensor.mpl.gz) |
| ⟨11,16,31⟩ | **3199** | Q | aligned output groups | [JSON](../schemes/frames/11x16x31_m3199_Q.json.gz) · [TXT](../schemes/frames/11x16x31_3199.txt.gz) · [Maple](maple/frames/11x16x31_rank3199_tensor.mpl.gz) |
| ⟨11,17,26⟩ | **2897** | Q | aligned output groups | [JSON](../schemes/frames/11x17x26_m2897_Q.json.gz) · [TXT](../schemes/frames/11x17x26_2897.txt.gz) · [Maple](maple/frames/11x17x26_rank2897_tensor.mpl.gz) |
| ⟨11,26,28⟩ | **4604** | Q | sum of rectangular blocks | [JSON](../schemes/frames/11x26x28_m4604_Q.json.gz) · [TXT](../schemes/frames/11x26x28_4604.txt.gz) · [Maple](maple/frames/11x26x28_rank4604_tensor.mpl.gz) |
| ⟨11,26,29⟩ | **4758** | Q | sum of rectangular blocks | [JSON](../schemes/frames/11x26x29_m4758_Q.json.gz) · [TXT](../schemes/frames/11x26x29_4758.txt.gz) · [Maple](maple/frames/11x26x29_rank4758_tensor.mpl.gz) |
| ⟨11,27,32⟩ | **5431** | Q | sum of rectangular blocks | [JSON](../schemes/frames/11x27x32_m5431_Q.json.gz) · [TXT](../schemes/frames/11x27x32_5431.txt.gz) · [Maple](maple/frames/11x27x32_rank5431_tensor.mpl.gz) |
| ⟨11,28,29⟩ | **5157** | Q | sum of rectangular blocks | [JSON](../schemes/frames/11x28x29_m5157_Q.json.gz) · [TXT](../schemes/frames/11x28x29_5157.txt.gz) · [Maple](maple/frames/11x28x29_rank5157_tensor.mpl.gz) |
| ⟨11,29,29⟩ | **5329** | Q | sum of rectangular blocks | [JSON](../schemes/frames/11x29x29_m5329_Q.json.gz) · [TXT](../schemes/frames/11x29x29_5329.txt.gz) · [Maple](maple/frames/11x29x29_rank5329_tensor.mpl.gz) |
| ⟨12,13,16⟩ | **1500** | Q | aligned output groups | [JSON](../schemes/frames/12x13x16_m1500_Q.json.gz) · [TXT](../schemes/frames/12x13x16_1500.txt.gz) · [Maple](maple/frames/12x13x16_rank1500_tensor.mpl.gz) |
| ⟨12,13,17⟩ | **1607** | Q | aligned output groups | [JSON](../schemes/frames/12x13x17_m1607_Q.json.gz) · [TXT](../schemes/frames/12x13x17_1607.txt.gz) · [Maple](maple/frames/12x13x17_rank1607_tensor.mpl.gz) |
| ⟨12,14,21⟩ | **2102** | Q | aligned output groups | [JSON](../schemes/frames/12x14x21_m2102_Q.json.gz) · [TXT](../schemes/frames/12x14x21_2102.txt.gz) · [Maple](maple/frames/12x14x21_rank2102_tensor.mpl.gz) |
| ⟨12,14,26⟩ | **2567** | Q | sum of rectangular blocks | [JSON](../schemes/frames/12x14x26_m2567_Q.json.gz) · [TXT](../schemes/frames/12x14x26_2567.txt.gz) · [Maple](maple/frames/12x14x26_rank2567_tensor.mpl.gz) |
| ⟨12,15,29⟩ | **2987** | Q | aligned output groups | [JSON](../schemes/frames/12x15x29_m2987_Q.json.gz) · [TXT](../schemes/frames/12x15x29_2987.txt.gz) · [Maple](maple/frames/12x15x29_rank2987_tensor.mpl.gz) |
| ⟨12,20,26⟩ | **3575** | Q | aligned output groups | [JSON](../schemes/frames/12x20x26_m3575_Q.json.gz) · [TXT](../schemes/frames/12x20x26_3575.txt.gz) · [Maple](maple/frames/12x20x26_rank3575_tensor.mpl.gz) |
| ⟨12,23,23⟩ | **3630** | Q | sum of rectangular blocks | [JSON](../schemes/frames/12x23x23_m3630_Q.json.gz) · [TXT](../schemes/frames/12x23x23_3630.txt.gz) · [Maple](maple/frames/12x23x23_rank3630_tensor.mpl.gz) |
| ⟨12,26,31⟩ | **5358** | Q | sum of rectangular blocks | [JSON](../schemes/frames/12x26x31_m5358_Q.json.gz) · [TXT](../schemes/frames/12x26x31_5358.txt.gz) · [Maple](maple/frames/12x26x31_rank5358_tensor.mpl.gz) |
| ⟨12,26,32⟩ | **5541** | Q | sum of rectangular blocks | [JSON](../schemes/frames/12x26x32_m5541_Q.json.gz) · [TXT](../schemes/frames/12x26x32_5541.txt.gz) · [Maple](maple/frames/12x26x32_rank5541_tensor.mpl.gz) |
| ⟨13,13,17⟩ | **1770** | Q | aligned output groups | [JSON](../schemes/frames/13x13x17_m1770_Q.json.gz) · [TXT](../schemes/frames/13x13x17_1770.txt.gz) · [Maple](maple/frames/13x13x17_rank1770_tensor.mpl.gz) |
| ⟨13,13,18⟩ | **1836** | Q | aligned output groups | [JSON](../schemes/frames/13x13x18_m1836_Q.json.gz) · [TXT](../schemes/frames/13x13x18_1836.txt.gz) · [Maple](maple/frames/13x13x18_rank1836_tensor.mpl.gz) |
| ⟨13,13,20⟩ | **2070** | Z | aligned output groups | [JSON](../schemes/frames/13x13x20_m2070_Z.json.gz) · [TXT](../schemes/frames/13x13x20_2070.txt.gz) · [Maple](maple/frames/13x13x20_rank2070_tensor.mpl.gz) |
| ⟨13,13,21⟩ | **2154** | Q | aligned output groups | [JSON](../schemes/frames/13x13x21_m2154_Q.json.gz) · [TXT](../schemes/frames/13x13x21_2154.txt.gz) · [Maple](maple/frames/13x13x21_rank2154_tensor.mpl.gz) |
| ⟨13,14,17⟩ | **1906** | Z | matched output directions | [JSON](../schemes/frames/13x14x17_m1906_Z.json.gz) · [TXT](../schemes/frames/13x14x17_1906.txt.gz) · [Maple](maple/frames/13x14x17_rank1906_tensor.mpl.gz) |
| ⟨13,14,20⟩ | **2211** | Z | aligned output groups | [JSON](../schemes/frames/13x14x20_m2211_Z.json.gz) · [TXT](../schemes/frames/13x14x20_2211.txt.gz) · [Maple](maple/frames/13x14x20_rank2211_tensor.mpl.gz) |
| ⟨13,16,30⟩ | **3615** | Q | aligned output groups | [JSON](../schemes/frames/13x16x30_m3615_Q.json.gz) · [TXT](../schemes/frames/13x16x30_3615.txt.gz) · [Maple](maple/frames/13x16x30_rank3615_tensor.mpl.gz) |
| ⟨13,17,20⟩ | **2634** | Z | aligned output groups | [JSON](../schemes/frames/13x17x20_m2634_Z.json.gz) · [TXT](../schemes/frames/13x17x20_2634.txt.gz) · [Maple](maple/frames/13x17x20_rank2634_tensor.mpl.gz) |
| ⟨13,17,25⟩ | **3259** | Q | aligned output groups | [JSON](../schemes/frames/13x17x25_m3259_Q.json.gz) · [TXT](../schemes/frames/13x17x25_3259.txt.gz) · [Maple](maple/frames/13x17x25_rank3259_tensor.mpl.gz) |
| ⟨13,17,27⟩ | **3492** | Q | aligned output groups | [JSON](../schemes/frames/13x17x27_m3492_Q.json.gz) · [TXT](../schemes/frames/13x17x27_3492.txt.gz) · [Maple](maple/frames/13x17x27_rank3492_tensor.mpl.gz) |
| ⟨13,17,28⟩ | **3606** | Q | aligned output groups | [JSON](../schemes/frames/13x17x28_m3606_Q.json.gz) · [TXT](../schemes/frames/13x17x28_3606.txt.gz) · [Maple](maple/frames/13x17x28_rank3606_tensor.mpl.gz) |
| ⟨13,18,25⟩ | **3387** | Q | aligned output groups | [JSON](../schemes/frames/13x18x25_m3387_Q.json.gz) · [TXT](../schemes/frames/13x18x25_3387.txt.gz) · [Maple](maple/frames/13x18x25_rank3387_tensor.mpl.gz) |
| ⟨13,18,26⟩ | **3531** | Q | aligned output groups | [JSON](../schemes/frames/13x18x26_m3531_Q.json.gz) · [TXT](../schemes/frames/13x18x26_3531.txt.gz) · [Maple](maple/frames/13x18x26_rank3531_tensor.mpl.gz) |
| ⟨13,20,23⟩ | **3490** | Z | aligned output groups | [JSON](../schemes/frames/13x20x23_m3490_Z.json.gz) · [TXT](../schemes/frames/13x20x23_3490.txt.gz) · [Maple](maple/frames/13x20x23_rank3490_tensor.mpl.gz) |
| ⟨13,20,25⟩ | **3782** | ZT | aligned output groups | [JSON](../schemes/frames/13x20x25_m3782_ZT.json.gz) · [TXT](../schemes/frames/13x20x25_3782.txt.gz) · [Maple](maple/frames/13x20x25_rank3782_tensor.mpl.gz) |
| ⟨13,20,26⟩ | **3929** | ZT | aligned output groups | [JSON](../schemes/frames/13x20x26_m3929_ZT.json.gz) · [TXT](../schemes/frames/13x20x26_3929.txt.gz) · [Maple](maple/frames/13x20x26_rank3929_tensor.mpl.gz) |
| ⟨13,21,22⟩ | **3510** | Q | aligned output groups | [JSON](../schemes/frames/13x21x22_m3510_Q.json.gz) · [TXT](../schemes/frames/13x21x22_3510.txt.gz) · [Maple](maple/frames/13x21x22_rank3510_tensor.mpl.gz) |
| ⟨13,21,23⟩ | **3649** | Q | aligned output groups | [JSON](../schemes/frames/13x21x23_m3649_Q.json.gz) · [TXT](../schemes/frames/13x21x23_3649.txt.gz) · [Maple](maple/frames/13x21x23_rank3649_tensor.mpl.gz) |
| ⟨13,22,23⟩ | **3865** | Q | aligned output groups | [JSON](../schemes/frames/13x22x23_m3865_Q.json.gz) · [TXT](../schemes/frames/13x22x23_3865.txt.gz) · [Maple](maple/frames/13x22x23_rank3865_tensor.mpl.gz) |
| ⟨14,14,14⟩ | **1586** | Q | even aggregation | [JSON](../schemes/frames/14x14x14_m1586_Q.json.gz) · [TXT](../schemes/frames/14x14x14_1586.txt.gz) · [Maple](maple/frames/14x14x14_rank1586_tensor.mpl.gz) |
| ⟨14,16,16⟩ | **2098** | Q | restricted aggregation | [JSON](../schemes/frames/14x16x16_m2098_Q.json.gz) · [TXT](../schemes/frames/14x16x16_2098.txt.gz) · [Maple](maple/frames/14x16x16_rank2098_tensor.mpl.gz) |
| ⟨14,16,21⟩ | **2791** | Q | aligned output groups | [JSON](../schemes/frames/14x16x21_m2791_Q.json.gz) · [TXT](../schemes/frames/14x16x21_2791.txt.gz) · [Maple](maple/frames/14x16x21_rank2791_tensor.mpl.gz) |
| ⟨14,16,26⟩ | **3408** | Q | aligned output groups | [JSON](../schemes/frames/14x16x26_m3408_Q.json.gz) · [TXT](../schemes/frames/14x16x26_3408.txt.gz) · [Maple](maple/frames/14x16x26_rank3408_tensor.mpl.gz) |
| ⟨14,16,27⟩ | **3492** | Q | aligned output groups | [JSON](../schemes/frames/14x16x27_m3492_Q.json.gz) · [TXT](../schemes/frames/14x16x27_3492.txt.gz) · [Maple](maple/frames/14x16x27_rank3492_tensor.mpl.gz) |
| ⟨14,17,27⟩ | **3750** | Q | aligned output groups | [JSON](../schemes/frames/14x17x27_m3750_Q.json.gz) · [TXT](../schemes/frames/14x17x27_3750.txt.gz) · [Maple](maple/frames/14x17x27_rank3750_tensor.mpl.gz) |
| ⟨14,17,28⟩ | **3888** | Z | aligned output groups | [JSON](../schemes/frames/14x17x28_m3888_Z.json.gz) · [TXT](../schemes/frames/14x17x28_3888.txt.gz) · [Maple](maple/frames/14x17x28_rank3888_tensor.mpl.gz) |
| ⟨14,18,28⟩ | **4037** | ZT | aligned output groups | [JSON](../schemes/frames/14x18x28_m4037_ZT.json.gz) · [TXT](../schemes/frames/14x18x28_4037.txt.gz) · [Maple](maple/frames/14x18x28_rank4037_tensor.mpl.gz) |
| ⟨14,19,28⟩ | **4325** | Z | aligned output groups | [JSON](../schemes/frames/14x19x28_m4325_Z.json.gz) · [TXT](../schemes/frames/14x19x28_4325.txt.gz) · [Maple](maple/frames/14x19x28_rank4325_tensor.mpl.gz) |
| ⟨14,20,21⟩ | **3415** | Z | aligned output groups | [JSON](../schemes/frames/14x20x21_m3415_Z.json.gz) · [TXT](../schemes/frames/14x20x21_3415.txt.gz) · [Maple](maple/frames/14x20x21_rank3415_tensor.mpl.gz) |
| ⟨14,20,28⟩ | **4511** | Z | aligned output groups | [JSON](../schemes/frames/14x20x28_m4511_Z.json.gz) · [TXT](../schemes/frames/14x20x28_4511.txt.gz) · [Maple](maple/frames/14x20x28_rank4511_tensor.mpl.gz) |
| ⟨14,21,22⟩ | **3782** | ZT | aligned output groups | [JSON](../schemes/frames/14x21x22_m3782_ZT.json.gz) · [TXT](../schemes/frames/14x21x22_3782.txt.gz) · [Maple](maple/frames/14x21x22_rank3782_tensor.mpl.gz) |
| ⟨15,19,28⟩ | **4522** | Z | aligned output groups | [JSON](../schemes/frames/15x19x28_m4522_Z.json.gz) · [TXT](../schemes/frames/15x19x28_4522.txt.gz) · [Maple](maple/frames/15x19x28_rank4522_tensor.mpl.gz) |
| ⟨15,20,20⟩ | **3453** | Z | aligned output groups | [JSON](../schemes/frames/15x20x20_m3453_Z.json.gz) · [TXT](../schemes/frames/15x20x20_3453.txt.gz) · [Maple](maple/frames/15x20x20_rank3453_tensor.mpl.gz) |
| ⟨15,20,23⟩ | **3946** | Z | aligned output groups | [JSON](../schemes/frames/15x20x23_m3946_Z.json.gz) · [TXT](../schemes/frames/15x20x23_3946.txt.gz) · [Maple](maple/frames/15x20x23_rank3946_tensor.mpl.gz) |
| ⟨15,20,27⟩ | **4558** | Z | aligned output groups | [JSON](../schemes/frames/15x20x27_m4558_Z.json.gz) · [TXT](../schemes/frames/15x20x27_4558.txt.gz) · [Maple](maple/frames/15x20x27_rank4558_tensor.mpl.gz) |
| ⟨15,20,28⟩ | **4707** | Z | aligned output groups | [JSON](../schemes/frames/15x20x28_m4707_Z.json.gz) · [TXT](../schemes/frames/15x20x28_4707.txt.gz) · [Maple](maple/frames/15x20x28_rank4707_tensor.mpl.gz) |
| ⟨15,20,31⟩ | **5118** | Z | aligned output groups | [JSON](../schemes/frames/15x20x31_m5118_Z.json.gz) · [TXT](../schemes/frames/15x20x31_5118.txt.gz) · [Maple](maple/frames/15x20x31_rank5118_tensor.mpl.gz) |
| ⟨15,32,32⟩ | **8268** | Q | sum of rectangular blocks | [JSON](../schemes/frames/15x32x32_m8268_Q.json.gz) · [TXT](../schemes/frames/15x32x32_8268.txt.gz) · [Maple](maple/frames/15x32x32_rank8268_tensor.mpl.gz) |
| ⟨16,16,16⟩ | **2228** | Q | even aggregation | [JSON](../schemes/frames/16x16x16_m2228_Q.json.gz) · [TXT](../schemes/frames/16x16x16_2228.txt.gz) · [Maple](maple/frames/16x16x16_rank2228_tensor.mpl.gz) |
| ⟨16,18,18⟩ | **2876** | Q | restricted aggregation | [JSON](../schemes/frames/16x18x18_m2876_Q.json.gz) · [TXT](../schemes/frames/16x18x18_2876.txt.gz) · [Maple](maple/frames/16x18x18_rank2876_tensor.mpl.gz) |
| ⟨16,18,25⟩ | **4056** | Q | aligned output groups | [JSON](../schemes/frames/16x18x25_m4056_Q.json.gz) · [TXT](../schemes/frames/16x18x25_4056.txt.gz) · [Maple](maple/frames/16x18x25_rank4056_tensor.mpl.gz) |
| ⟨16,24,31⟩ | **6453** | Q | aligned output groups | [JSON](../schemes/frames/16x24x31_m6453_Q.json.gz) · [TXT](../schemes/frames/16x24x31_6453.txt.gz) · [Maple](maple/frames/16x24x31_rank6453_tensor.mpl.gz) |
| ⟨16,29,30⟩ | **7575** | Q | aligned output groups | [JSON](../schemes/frames/16x29x30_m7575_Q.json.gz) · [TXT](../schemes/frames/16x29x30_7575.txt.gz) · [Maple](maple/frames/16x29x30_rank7575_tensor.mpl.gz) |
| ⟨17,21,32⟩ | **6298** | Q | sum of rectangular blocks | [JSON](../schemes/frames/17x21x32_m6298_Q.json.gz) · [TXT](../schemes/frames/17x21x32_6298.txt.gz) · [Maple](maple/frames/17x21x32_rank6298_tensor.mpl.gz) |
| ⟨18,18,18⟩ | **3022** | Q | even aggregation | [JSON](../schemes/frames/18x18x18_m3022_Q.json.gz) · [TXT](../schemes/frames/18x18x18_3022.txt.gz) · [Maple](maple/frames/18x18x18_rank3022_tensor.mpl.gz) |
| ⟨18,18,27⟩ | **4622** | Q | sum with aggregated blocks | [JSON](../schemes/frames/18x18x27_m4622_Q.json.gz) · [TXT](../schemes/frames/18x18x27_4622.txt.gz) · [Maple](maple/frames/18x18x27_rank4622_tensor.mpl.gz) |
| ⟨18,20,20⟩ | **3822** | Q | restricted aggregation | [JSON](../schemes/frames/18x20x20_m3822_Q.json.gz) · [TXT](../schemes/frames/18x20x20_3822.txt.gz) · [Maple](maple/frames/18x20x20_rank3822_tensor.mpl.gz) |
| ⟨18,20,27⟩ | **5306** | Q | sum with aggregated blocks | [JSON](../schemes/frames/18x20x27_m5306_Q.json.gz) · [TXT](../schemes/frames/18x20x27_5306.txt.gz) · [Maple](maple/frames/18x20x27_rank5306_tensor.mpl.gz) |
| ⟨18,21,32⟩ | **6533** | Q | sum of rectangular blocks | [JSON](../schemes/frames/18x21x32_m6533_Q.json.gz) · [TXT](../schemes/frames/18x21x32_6533.txt.gz) · [Maple](maple/frames/18x21x32_rank6533_tensor.mpl.gz) |
| ⟨18,22,22⟩ | **4765** | Q | restricted aggregation | [JSON](../schemes/frames/18x22x22_m4765_Q.json.gz) · [TXT](../schemes/frames/18x22x22_4765.txt.gz) · [Maple](maple/frames/18x22x22_rank4765_tensor.mpl.gz) |
| ⟨18,22,26⟩ | **5698** | Q | aligned output groups | [JSON](../schemes/frames/18x22x26_m5698_Q.json.gz) · [TXT](../schemes/frames/18x22x26_5698.txt.gz) · [Maple](maple/frames/18x22x26_rank5698_tensor.mpl.gz) |
| ⟨19,25,28⟩ | **7375** | Q | matched output directions | [JSON](../schemes/frames/19x25x28_m7375_Q.json.gz) · [TXT](../schemes/frames/19x25x28_7375.txt.gz) · [Maple](maple/frames/19x25x28_rank7375_tensor.mpl.gz) |
| ⟨20,20,20⟩ | **3984** | Q | even aggregation | [JSON](../schemes/frames/20x20x20_m3984_Q.json.gz) · [TXT](../schemes/frames/20x20x20_3984.txt.gz) · [Maple](maple/frames/20x20x20_rank3984_tensor.mpl.gz) |
| ⟨20,20,22⟩ | **4549** | Q | sum with aggregated blocks | [JSON](../schemes/frames/20x20x22_m4549_Q.json.gz) · [TXT](../schemes/frames/20x20x22_4549.txt.gz) · [Maple](maple/frames/20x20x22_rank4549_tensor.mpl.gz) |
| ⟨20,20,28⟩ | **5898** | Q | sum with aggregated blocks | [JSON](../schemes/frames/20x20x28_m5898_Q.json.gz) · [TXT](../schemes/frames/20x20x28_5898.txt.gz) · [Maple](maple/frames/20x20x28_rank5898_tensor.mpl.gz) |
| ⟨20,20,32⟩ | **6749** | Q | sum with aggregated blocks | [JSON](../schemes/frames/20x20x32_m6749_Q.json.gz) · [TXT](../schemes/frames/20x20x32_6749.txt.gz) · [Maple](maple/frames/20x20x32_rank6749_tensor.mpl.gz) |
| ⟨20,22,22⟩ | **4952** | Q | restricted aggregation | [JSON](../schemes/frames/20x22x22_m4952_Q.json.gz) · [TXT](../schemes/frames/20x22x22_4952.txt.gz) · [Maple](maple/frames/20x22x22_rank4952_tensor.mpl.gz) |
| ⟨20,22,24⟩ | **5570** | Q | sum with aggregated blocks | [JSON](../schemes/frames/20x22x24_m5570_Q.json.gz) · [TXT](../schemes/frames/20x22x24_5570.txt.gz) · [Maple](maple/frames/20x22x24_rank5570_tensor.mpl.gz) |
| ⟨20,22,25⟩ | **5889** | Q | sum of aligned blocks | [JSON](../schemes/frames/20x22x25_m5889_Q.json.gz) · [TXT](../schemes/frames/20x22x25_5889.txt.gz) · [Maple](maple/frames/20x22x25_rank5889_tensor.mpl.gz) |
| ⟨20,22,31⟩ | **7270** | Q | sum with aggregated blocks | [JSON](../schemes/frames/20x22x31_m7270_Q.json.gz) · [TXT](../schemes/frames/20x22x31_7270.txt.gz) · [Maple](maple/frames/20x22x31_rank7270_tensor.mpl.gz) |
| ⟨20,22,32⟩ | **7570** | Q | sum of aligned blocks | [JSON](../schemes/frames/20x22x32_m7570_Q.json.gz) · [TXT](../schemes/frames/20x22x32_7570.txt.gz) · [Maple](maple/frames/20x22x32_rank7570_tensor.mpl.gz) |
| ⟨20,24,24⟩ | **6079** | Q | restricted aggregation | [JSON](../schemes/frames/20x24x24_m6079_Q.json.gz) · [TXT](../schemes/frames/20x24x24_6079.txt.gz) · [Maple](maple/frames/20x24x24_rank6079_tensor.mpl.gz) |
| ⟨20,25,31⟩ | **8412** | Z | aligned output groups | [JSON](../schemes/frames/20x25x31_m8412_Z.json.gz) · [TXT](../schemes/frames/20x25x31_8412.txt.gz) · [Maple](maple/frames/20x25x31_rank8412_tensor.mpl.gz) |
| ⟨20,28,29⟩ | **8817** | Q | sum with aggregated blocks | [JSON](../schemes/frames/20x28x29_m8817_Q.json.gz) · [TXT](../schemes/frames/20x28x29_8817.txt.gz) · [Maple](maple/frames/20x28x29_rank8817_tensor.mpl.gz) |
| ⟨20,28,31⟩ | **9368** | Z | aligned output groups | [JSON](../schemes/frames/20x28x31_m9368_Z.json.gz) · [TXT](../schemes/frames/20x28x31_9368.txt.gz) · [Maple](maple/frames/20x28x31_rank9368_tensor.mpl.gz) |
| ⟨21,30,32⟩ | **10776** | Q | aligned output groups | [JSON](../schemes/frames/21x30x32_m10776_Q.json.gz) · [TXT](../schemes/frames/21x30x32_10776.txt.gz) · [Maple](maple/frames/21x30x32_rank10776_tensor.mpl.gz) |
| ⟨22,22,22⟩ | **5130** | Q | even aggregation | [JSON](../schemes/frames/22x22x22_m5130_Q.json.gz) · [TXT](../schemes/frames/22x22x22_5130.txt.gz) · [Maple](maple/frames/22x22x22_rank5130_tensor.mpl.gz) |
| ⟨22,22,24⟩ | **5811** | Q | sum with aggregated blocks | [JSON](../schemes/frames/22x22x24_m5811_Q.json.gz) · [TXT](../schemes/frames/22x22x24_5811.txt.gz) · [Maple](maple/frames/22x22x24_rank5811_tensor.mpl.gz) |
| ⟨22,24,24⟩ | **6282** | Q | restricted aggregation | [JSON](../schemes/frames/22x24x24_m6282_Q.json.gz) · [TXT](../schemes/frames/22x24x24_6282.txt.gz) · [Maple](maple/frames/22x24x24_rank6282_tensor.mpl.gz) |
| ⟨22,24,27⟩ | **7386** | Q | sum of aligned blocks | [JSON](../schemes/frames/22x24x27_m7386_Q.json.gz) · [TXT](../schemes/frames/22x24x27_7386.txt.gz) · [Maple](maple/frames/22x24x27_rank7386_tensor.mpl.gz) |
| ⟨22,26,26⟩ | **7609** | Q | restricted aggregation | [JSON](../schemes/frames/22x26x26_m7609_Q.json.gz) · [TXT](../schemes/frames/22x26x26_7609.txt.gz) · [Maple](maple/frames/22x26x26_rank7609_tensor.mpl.gz) |
| ⟨22,26,28⟩ | **8411** | Q | sum with aggregated blocks | [JSON](../schemes/frames/22x26x28_m8411_Q.json.gz) · [TXT](../schemes/frames/22x26x28_8411.txt.gz) · [Maple](maple/frames/22x26x28_rank8411_tensor.mpl.gz) |
| ⟨24,24,24⟩ | **6476** | Q | even aggregation | [JSON](../schemes/frames/24x24x24_m6476_Q.json.gz) · [TXT](../schemes/frames/24x24x24_6476.txt.gz) · [Maple](maple/frames/24x24x24_rank6476_tensor.mpl.gz) |
| ⟨24,24,30⟩ | **8516** | Q | sum with aggregated blocks | [JSON](../schemes/frames/24x24x30_m8516_Q.json.gz) · [TXT](../schemes/frames/24x24x30_8516.txt.gz) · [Maple](maple/frames/24x24x30_rank8516_tensor.mpl.gz) |
| ⟨24,24,32⟩ | **9158** | Q | sum with aggregated blocks | [JSON](../schemes/frames/24x24x32_m9158_Q.json.gz) · [TXT](../schemes/frames/24x24x32_9158.txt.gz) · [Maple](maple/frames/24x24x32_rank9158_tensor.mpl.gz) |
| ⟨24,26,26⟩ | **7828** | Q | restricted aggregation | [JSON](../schemes/frames/24x26x26_m7828_Q.json.gz) · [TXT](../schemes/frames/24x26x26_7828.txt.gz) · [Maple](maple/frames/24x26x26_rank7828_tensor.mpl.gz) |
| ⟨24,26,29⟩ | **9146** | Q | sum of aligned blocks | [JSON](../schemes/frames/24x26x29_m9146_Q.json.gz) · [TXT](../schemes/frames/24x26x29_9146.txt.gz) · [Maple](maple/frames/24x26x29_rank9146_tensor.mpl.gz) |
| ⟨24,28,28⟩ | **9371** | Q | restricted aggregation | [JSON](../schemes/frames/24x28x28_m9371_Q.json.gz) · [TXT](../schemes/frames/24x28x28_9371.txt.gz) · [Maple](maple/frames/24x28x28_rank9371_tensor.mpl.gz) |
| ⟨24,28,30⟩ | **10286** | Q | sum with aggregated blocks | [JSON](../schemes/frames/24x28x30_m10286_Q.json.gz) · [TXT](../schemes/frames/24x28x30_10286.txt.gz) · [Maple](maple/frames/24x28x30_rank10286_tensor.mpl.gz) |
| ⟨24,28,32⟩ | **11023** | Q | sum with aggregated blocks | [JSON](../schemes/frames/24x28x32_m11023_Q.json.gz) · [TXT](../schemes/frames/24x28x32_11023.txt.gz) · [Maple](maple/frames/24x28x32_rank11023_tensor.mpl.gz) |
| ⟨26,26,26⟩ | **8038** | Q | even aggregation | [JSON](../schemes/frames/26x26x26_m8038_Q.json.gz) · [TXT](../schemes/frames/26x26x26_8038.txt.gz) · [Maple](maple/frames/26x26x26_rank8038_tensor.mpl.gz) |
| ⟨26,26,28⟩ | **8971** | Q | sum with aggregated blocks | [JSON](../schemes/frames/26x26x28_m8971_Q.json.gz) · [TXT](../schemes/frames/26x26x28_8971.txt.gz) · [Maple](maple/frames/26x26x28_rank8971_tensor.mpl.gz) |
| ⟨26,26,30⟩ | **9710** | Q | sum with aggregated blocks | [JSON](../schemes/frames/26x26x30_m9710_Q.json.gz) · [TXT](../schemes/frames/26x26x30_9710.txt.gz) · [Maple](maple/frames/26x26x30_rank9710_tensor.mpl.gz) |
| ⟨26,28,28⟩ | **9606** | Q | restricted aggregation | [JSON](../schemes/frames/26x28x28_m9606_Q.json.gz) · [TXT](../schemes/frames/26x28x28_9606.txt.gz) · [Maple](maple/frames/26x28x28_rank9606_tensor.mpl.gz) |
| ⟨26,28,31⟩ | **11156** | Q | sum of aligned blocks | [JSON](../schemes/frames/26x28x31_m11156_Q.json.gz) · [TXT](../schemes/frames/26x28x31_11156.txt.gz) · [Maple](maple/frames/26x28x31_rank11156_tensor.mpl.gz) |
| ⟨26,30,30⟩ | **11381** | Q | restricted aggregation | [JSON](../schemes/frames/26x30x30_m11381_Q.json.gz) · [TXT](../schemes/frames/26x30x30_11381.txt.gz) · [Maple](maple/frames/26x30x30_rank11381_tensor.mpl.gz) |
| ⟨28,28,28⟩ | **9832** | Q | even aggregation | [JSON](../schemes/frames/28x28x28_m9832_Q.json.gz) · [TXT](../schemes/frames/28x28x28_9832.txt.gz) · [Maple](maple/frames/28x28x28_rank9832_tensor.mpl.gz) |
| ⟨28,28,30⟩ | **10916** | Q | sum with aggregated blocks | [JSON](../schemes/frames/28x28x30_m10916_Q.json.gz) · [TXT](../schemes/frames/28x28x30_10916.txt.gz) · [Maple](maple/frames/28x28x30_rank10916_tensor.mpl.gz) |
| ⟨28,28,32⟩ | **11732** | Q | sum with aggregated blocks | [JSON](../schemes/frames/28x28x32_m11732_Q.json.gz) · [TXT](../schemes/frames/28x28x32_11732.txt.gz) · [Maple](maple/frames/28x28x32_rank11732_tensor.mpl.gz) |
| ⟨28,30,30⟩ | **11632** | Q | restricted aggregation | [JSON](../schemes/frames/28x30x30_m11632_Q.json.gz) · [TXT](../schemes/frames/28x30x30_11632.txt.gz) · [Maple](maple/frames/28x30x30_rank11632_tensor.mpl.gz) |
| ⟨28,32,32⟩ | **13655** | Q | restricted aggregation | [JSON](../schemes/frames/28x32x32_m13655_Q.json.gz) · [TXT](../schemes/frames/28x32x32_13655.txt.gz) · [Maple](maple/frames/28x32x32_rank13655_tensor.mpl.gz) |
| ⟨30,30,30⟩ | **11874** | Q | even aggregation | [JSON](../schemes/frames/30x30x30_m11874_Q.json.gz) · [TXT](../schemes/frames/30x30x30_11874.txt.gz) · [Maple](maple/frames/30x30x30_rank11874_tensor.mpl.gz) |
| ⟨30,30,32⟩ | **13127** | Q | sum with aggregated blocks | [JSON](../schemes/frames/30x30x32_m13127_Q.json.gz) · [TXT](../schemes/frames/30x30x32_13127.txt.gz) · [Maple](maple/frames/30x30x32_rank13127_tensor.mpl.gz) |
| ⟨30,32,32⟩ | **13922** | Q | restricted aggregation | [JSON](../schemes/frames/30x32x32_m13922_Q.json.gz) · [TXT](../schemes/frames/30x32x32_13922.txt.gz) · [Maple](maple/frames/30x32x32_rank13922_tensor.mpl.gz) |
| ⟨32,32,32⟩ | **14180** | Q | even aggregation | [JSON](../schemes/frames/32x32x32_m14180_Q.json.gz) · [TXT](../schemes/frames/32x32x32_14180.txt.gz) · [Maple](maple/frames/32x32x32_rank14180_tensor.mpl.gz) |

## Paired blocks

[Construction notes](../construction/paired_blocks/README.md)

| Format | Products | Class | Method | Coefficients |
|---|---:|---|---|---|
| ⟨4,11,17⟩ | **515** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/4x11x17_m515_Q.json.gz) · [TXT](../schemes/paired_blocks/4x11x17_515.txt.gz) · [Maple](maple/paired_blocks/4x11x17_rank515_tensor.mpl.gz) |
| ⟨4,12,19⟩ | **608** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/4x12x19_m608_Q.json.gz) · [TXT](../schemes/paired_blocks/4x12x19_608.txt.gz) · [Maple](maple/paired_blocks/4x12x19_rank608_tensor.mpl.gz) |
| ⟨4,12,27⟩ | **861** | Z | balanced grouped blocks | [JSON](../schemes/paired_blocks/4x12x27_m861_Z.json.gz) · [TXT](../schemes/paired_blocks/4x12x27_861.txt.gz) · [Maple](maple/paired_blocks/4x12x27_rank861_tensor.mpl.gz) |
| ⟨4,12,29⟩ | **923** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/4x12x29_m923_Q.json.gz) · [TXT](../schemes/paired_blocks/4x12x29_923.txt.gz) · [Maple](maple/paired_blocks/4x12x29_rank923_tensor.mpl.gz) |
| ⟨4,15,23⟩ | **901** | Z | balanced grouped blocks | [JSON](../schemes/paired_blocks/4x15x23_m901_Z.json.gz) · [TXT](../schemes/paired_blocks/4x15x23_901.txt.gz) · [Maple](maple/paired_blocks/4x15x23_rank901_tensor.mpl.gz) |
| ⟨4,15,25⟩ | **981** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/4x15x25_m981_Q.json.gz) · [TXT](../schemes/paired_blocks/4x15x25_981.txt.gz) · [Maple](maple/paired_blocks/4x15x25_rank981_tensor.mpl.gz) |
| ⟨4,15,27⟩ | **1056** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/4x15x27_m1056_Q.json.gz) · [TXT](../schemes/paired_blocks/4x15x27_1056.txt.gz) · [Maple](maple/paired_blocks/4x15x27_rank1056_tensor.mpl.gz) |
| ⟨4,16,21⟩ | **879** | Z | balanced grouped blocks | [JSON](../schemes/paired_blocks/4x16x21_m879_Z.json.gz) · [TXT](../schemes/paired_blocks/4x16x21_879.txt.gz) · [Maple](maple/paired_blocks/4x16x21_rank879_tensor.mpl.gz) |
| ⟨4,17,21⟩ | **930** | Z | balanced grouped blocks | [JSON](../schemes/paired_blocks/4x17x21_m930_Z.json.gz) · [TXT](../schemes/paired_blocks/4x17x21_930.txt.gz) · [Maple](maple/paired_blocks/4x17x21_rank930_tensor.mpl.gz) |
| ⟨4,17,22⟩ | **980** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/4x17x22_m980_Q.json.gz) · [TXT](../schemes/paired_blocks/4x17x22_980.txt.gz) · [Maple](maple/paired_blocks/4x17x22_rank980_tensor.mpl.gz) |
| ⟨4,17,28⟩ | **1240** | Z | balanced grouped blocks | [JSON](../schemes/paired_blocks/4x17x28_m1240_Z.json.gz) · [TXT](../schemes/paired_blocks/4x17x28_1240.txt.gz) · [Maple](maple/paired_blocks/4x17x28_rank1240_tensor.mpl.gz) |
| ⟨4,18,23⟩ | **1068** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/4x18x23_m1068_Q.json.gz) · [TXT](../schemes/paired_blocks/4x18x23_1068.txt.gz) · [Maple](maple/paired_blocks/4x18x23_rank1068_tensor.mpl.gz) |
| ⟨4,18,25⟩ | **1158** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/4x18x25_m1158_Q.json.gz) · [TXT](../schemes/paired_blocks/4x18x25_1158.txt.gz) · [Maple](maple/paired_blocks/4x18x25_rank1158_tensor.mpl.gz) |
| ⟨4,18,29⟩ | **1341** | Z | balanced grouped blocks | [JSON](../schemes/paired_blocks/4x18x29_m1341_Z.json.gz) · [TXT](../schemes/paired_blocks/4x18x29_1341.txt.gz) · [Maple](maple/paired_blocks/4x18x29_rank1341_tensor.mpl.gz) |
| ⟨4,18,31⟩ | **1431** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/4x18x31_m1431_Q.json.gz) · [TXT](../schemes/paired_blocks/4x18x31_1431.txt.gz) · [Maple](maple/paired_blocks/4x18x31_rank1431_tensor.mpl.gz) |
| ⟨4,19,21⟩ | **1029** | Z | balanced grouped blocks | [JSON](../schemes/paired_blocks/4x19x21_m1029_Z.json.gz) · [TXT](../schemes/paired_blocks/4x19x21_1029.txt.gz) · [Maple](maple/paired_blocks/4x19x21_rank1029_tensor.mpl.gz) |
| ⟨4,19,27⟩ | **1315** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/4x19x27_m1315_Q.json.gz) · [TXT](../schemes/paired_blocks/4x19x27_1315.txt.gz) · [Maple](maple/paired_blocks/4x19x27_rank1315_tensor.mpl.gz) |
| ⟨5,9,17⟩ | **520** | Q | elimination of factor pairs | [JSON](../schemes/paired_blocks/5x9x17_m520_Q.json.gz) · [TXT](../schemes/paired_blocks/5x9x17_520.txt.gz) · [Maple](maple/paired_blocks/5x9x17_rank520_tensor.mpl.gz) |
| ⟨5,9,19⟩ | **577** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/5x9x19_m577_Q.json.gz) · [TXT](../schemes/paired_blocks/5x9x19_577.txt.gz) · [Maple](maple/paired_blocks/5x9x19_rank577_tensor.mpl.gz) |
| ⟨5,11,17⟩ | **634** | Q | elimination of factor pairs | [JSON](../schemes/paired_blocks/5x11x17_m634_Q.json.gz) · [TXT](../schemes/paired_blocks/5x11x17_634.txt.gz) · [Maple](maple/paired_blocks/5x11x17_rank634_tensor.mpl.gz) |
| ⟨5,11,19⟩ | **708** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/5x11x19_m708_Q.json.gz) · [TXT](../schemes/paired_blocks/5x11x19_708.txt.gz) · [Maple](maple/paired_blocks/5x11x19_rank708_tensor.mpl.gz) |
| ⟨5,12,19⟩ | **762** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/5x12x19_m762_Q.json.gz) · [TXT](../schemes/paired_blocks/5x12x19_762.txt.gz) · [Maple](maple/paired_blocks/5x12x19_rank762_tensor.mpl.gz) |
| ⟨5,12,24⟩ | **931** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/5x12x24_m931_Q.json.gz) · [TXT](../schemes/paired_blocks/5x12x24_931.txt.gz) · [Maple](maple/paired_blocks/5x12x24_rank931_tensor.mpl.gz) |
| ⟨5,14,21⟩ | **971** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/5x14x21_m971_Q.json.gz) · [TXT](../schemes/paired_blocks/5x14x21_971.txt.gz) · [Maple](maple/paired_blocks/5x14x21_rank971_tensor.mpl.gz) |
| ⟨5,14,26⟩ | **1207** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/5x14x26_m1207_Q.json.gz) · [TXT](../schemes/paired_blocks/5x14x26_1207.txt.gz) · [Maple](maple/paired_blocks/5x14x26_rank1207_tensor.mpl.gz) |
| ⟨5,14,27⟩ | **1238** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/5x14x27_m1238_Q.json.gz) · [TXT](../schemes/paired_blocks/5x14x27_1238.txt.gz) · [Maple](maple/paired_blocks/5x14x27_rank1238_tensor.mpl.gz) |
| ⟨5,15,22⟩ | **1094** | Z | balanced grouped blocks | [JSON](../schemes/paired_blocks/5x15x22_m1094_Z.json.gz) · [TXT](../schemes/paired_blocks/5x15x22_1094.txt.gz) · [Maple](maple/paired_blocks/5x15x22_rank1094_tensor.mpl.gz) |
| ⟨5,15,29⟩ | **1403** | Q | elimination of factor pairs | [JSON](../schemes/paired_blocks/5x15x29_m1403_Q.json.gz) · [TXT](../schemes/paired_blocks/5x15x29_1403.txt.gz) · [Maple](maple/paired_blocks/5x15x29_rank1403_tensor.mpl.gz) |
| ⟨5,16,17⟩ | **914** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/5x16x17_m914_Q.json.gz) · [TXT](../schemes/paired_blocks/5x16x17_914.txt.gz) · [Maple](maple/paired_blocks/5x16x17_rank914_tensor.mpl.gz) |
| ⟨5,16,18⟩ | **946** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/5x16x18_m946_Q.json.gz) · [TXT](../schemes/paired_blocks/5x16x18_946.txt.gz) · [Maple](maple/paired_blocks/5x16x18_rank946_tensor.mpl.gz) |
| ⟨5,16,20⟩ | **1061** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/5x16x20_m1061_Q.json.gz) · [TXT](../schemes/paired_blocks/5x16x20_1061.txt.gz) · [Maple](maple/paired_blocks/5x16x20_rank1061_tensor.mpl.gz) |
| ⟨5,16,21⟩ | **1104** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/5x16x21_m1104_Q.json.gz) · [TXT](../schemes/paired_blocks/5x16x21_1104.txt.gz) · [Maple](maple/paired_blocks/5x16x21_rank1104_tensor.mpl.gz) |
| ⟨5,16,24⟩ | **1239** | Z | balanced grouped blocks | [JSON](../schemes/paired_blocks/5x16x24_m1239_Z.json.gz) · [TXT](../schemes/paired_blocks/5x16x24_1239.txt.gz) · [Maple](maple/paired_blocks/5x16x24_rank1239_tensor.mpl.gz) |
| ⟨5,16,28⟩ | **1445** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/5x16x28_m1445_Q.json.gz) · [TXT](../schemes/paired_blocks/5x16x28_1445.txt.gz) · [Maple](maple/paired_blocks/5x16x28_rank1445_tensor.mpl.gz) |
| ⟨5,16,32⟩ | **1641** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/5x16x32_m1641_Q.json.gz) · [TXT](../schemes/paired_blocks/5x16x32_1641.txt.gz) · [Maple](maple/paired_blocks/5x16x32_rank1641_tensor.mpl.gz) |
| ⟨5,17,22⟩ | **1238** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/5x17x22_m1238_Q.json.gz) · [TXT](../schemes/paired_blocks/5x17x22_1238.txt.gz) · [Maple](maple/paired_blocks/5x17x22_rank1238_tensor.mpl.gz) |
| ⟨5,17,26⟩ | **1463** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/5x17x26_m1463_Q.json.gz) · [TXT](../schemes/paired_blocks/5x17x26_1463.txt.gz) · [Maple](maple/paired_blocks/5x17x26_rank1463_tensor.mpl.gz) |
| ⟨5,18,20⟩ | **1178** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/5x18x20_m1178_Q.json.gz) · [TXT](../schemes/paired_blocks/5x18x20_1178.txt.gz) · [Maple](maple/paired_blocks/5x18x20_rank1178_tensor.mpl.gz) |
| ⟨5,18,23⟩ | **1350** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/5x18x23_m1350_Q.json.gz) · [TXT](../schemes/paired_blocks/5x18x23_1350.txt.gz) · [Maple](maple/paired_blocks/5x18x23_rank1350_tensor.mpl.gz) |
| ⟨5,18,26⟩ | **1528** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/5x18x26_m1528_Q.json.gz) · [TXT](../schemes/paired_blocks/5x18x26_1528.txt.gz) · [Maple](maple/paired_blocks/5x18x26_rank1528_tensor.mpl.gz) |
| ⟨5,19,20⟩ | **1257** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/5x19x20_m1257_Q.json.gz) · [TXT](../schemes/paired_blocks/5x19x20_1257.txt.gz) · [Maple](maple/paired_blocks/5x19x20_rank1257_tensor.mpl.gz) |
| ⟨5,19,21⟩ | **1310** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/5x19x21_m1310_Q.json.gz) · [TXT](../schemes/paired_blocks/5x19x21_1310.txt.gz) · [Maple](maple/paired_blocks/5x19x21_rank1310_tensor.mpl.gz) |
| ⟨5,19,23⟩ | **1436** | Z | elimination of factor pairs | [JSON](../schemes/paired_blocks/5x19x23_m1436_Z.json.gz) · [TXT](../schemes/paired_blocks/5x19x23_1436.txt.gz) · [Maple](maple/paired_blocks/5x19x23_rank1436_tensor.mpl.gz) |
| ⟨5,19,24⟩ | **1481** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/5x19x24_m1481_Q.json.gz) · [TXT](../schemes/paired_blocks/5x19x24_1481.txt.gz) · [Maple](maple/paired_blocks/5x19x24_rank1481_tensor.mpl.gz) |
| ⟨5,19,27⟩ | **1671** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/5x19x27_m1671_Q.json.gz) · [TXT](../schemes/paired_blocks/5x19x27_1671.txt.gz) · [Maple](maple/paired_blocks/5x19x27_rank1671_tensor.mpl.gz) |
| ⟨5,19,32⟩ | **1966** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/5x19x32_m1966_Q.json.gz) · [TXT](../schemes/paired_blocks/5x19x32_1966.txt.gz) · [Maple](maple/paired_blocks/5x19x32_rank1966_tensor.mpl.gz) |
| ⟨5,20,20⟩ | **1319** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/5x20x20_m1319_Q.json.gz) · [TXT](../schemes/paired_blocks/5x20x20_1319.txt.gz) · [Maple](maple/paired_blocks/5x20x20_rank1319_tensor.mpl.gz) |
| ⟨5,20,21⟩ | **1375** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/5x20x21_m1375_Q.json.gz) · [TXT](../schemes/paired_blocks/5x20x21_1375.txt.gz) · [Maple](maple/paired_blocks/5x20x21_rank1375_tensor.mpl.gz) |
| ⟨5,20,23⟩ | **1499** | Z | balanced grouped blocks | [JSON](../schemes/paired_blocks/5x20x23_m1499_Z.json.gz) · [TXT](../schemes/paired_blocks/5x20x23_1499.txt.gz) · [Maple](maple/paired_blocks/5x20x23_rank1499_tensor.mpl.gz) |
| ⟨5,20,24⟩ | **1540** | Z | balanced grouped blocks | [JSON](../schemes/paired_blocks/5x20x24_m1540_Z.json.gz) · [TXT](../schemes/paired_blocks/5x20x24_1540.txt.gz) · [Maple](maple/paired_blocks/5x20x24_rank1540_tensor.mpl.gz) |
| ⟨5,20,32⟩ | **2043** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/5x20x32_m2043_Q.json.gz) · [TXT](../schemes/paired_blocks/5x20x32_2043.txt.gz) · [Maple](maple/paired_blocks/5x20x32_rank2043_tensor.mpl.gz) |
| ⟨5,21,21⟩ | **1439** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/5x21x21_m1439_Q.json.gz) · [TXT](../schemes/paired_blocks/5x21x21_1439.txt.gz) · [Maple](maple/paired_blocks/5x21x21_rank1439_tensor.mpl.gz) |
| ⟨5,21,23⟩ | **1562** | Q | elimination of factor pairs | [JSON](../schemes/paired_blocks/5x21x23_m1562_Q.json.gz) · [TXT](../schemes/paired_blocks/5x21x23_1562.txt.gz) · [Maple](maple/paired_blocks/5x21x23_rank1562_tensor.mpl.gz) |
| ⟨5,21,27⟩ | **1836** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/5x21x27_m1836_Q.json.gz) · [TXT](../schemes/paired_blocks/5x21x27_1836.txt.gz) · [Maple](maple/paired_blocks/5x21x27_rank1836_tensor.mpl.gz) |
| ⟨5,21,29⟩ | **1946** | Q | elimination of factor pairs | [JSON](../schemes/paired_blocks/5x21x29_m1946_Q.json.gz) · [TXT](../schemes/paired_blocks/5x21x29_1946.txt.gz) · [Maple](maple/paired_blocks/5x21x29_rank1946_tensor.mpl.gz) |
| ⟨5,21,30⟩ | **1980** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/5x21x30_m1980_Q.json.gz) · [TXT](../schemes/paired_blocks/5x21x30_1980.txt.gz) · [Maple](maple/paired_blocks/5x21x30_rank1980_tensor.mpl.gz) |
| ⟨5,21,31⟩ | **2085** | Q | sum of balanced blocks | [JSON](../schemes/paired_blocks/5x21x31_m2085_Q.json.gz) · [TXT](../schemes/paired_blocks/5x21x31_2085.txt.gz) · [Maple](maple/paired_blocks/5x21x31_rank2085_tensor.mpl.gz) |
| ⟨5,21,32⟩ | **2145** | Q | sum of balanced blocks | [JSON](../schemes/paired_blocks/5x21x32_m2145_Q.json.gz) · [TXT](../schemes/paired_blocks/5x21x32_2145.txt.gz) · [Maple](maple/paired_blocks/5x21x32_rank2145_tensor.mpl.gz) |
| ⟨5,22,23⟩ | **1644** | Q | elimination of factor pairs | [JSON](../schemes/paired_blocks/5x22x23_m1644_Q.json.gz) · [TXT](../schemes/paired_blocks/5x22x23_1644.txt.gz) · [Maple](maple/paired_blocks/5x22x23_rank1644_tensor.mpl.gz) |
| ⟨5,23,23⟩ | **1712** | Q | elimination of factor pairs | [JSON](../schemes/paired_blocks/5x23x23_m1712_Q.json.gz) · [TXT](../schemes/paired_blocks/5x23x23_1712.txt.gz) · [Maple](maple/paired_blocks/5x23x23_rank1712_tensor.mpl.gz) |
| ⟨5,23,27⟩ | **1997** | Q | elimination of factor pairs | [JSON](../schemes/paired_blocks/5x23x27_m1997_Q.json.gz) · [TXT](../schemes/paired_blocks/5x23x27_1997.txt.gz) · [Maple](maple/paired_blocks/5x23x27_rank1997_tensor.mpl.gz) |
| ⟨5,23,28⟩ | **2067** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/5x23x28_m2067_Q.json.gz) · [TXT](../schemes/paired_blocks/5x23x28_2067.txt.gz) · [Maple](maple/paired_blocks/5x23x28_rank2067_tensor.mpl.gz) |
| ⟨5,24,27⟩ | **2058** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/5x24x27_m2058_Q.json.gz) · [TXT](../schemes/paired_blocks/5x24x27_2058.txt.gz) · [Maple](maple/paired_blocks/5x24x27_rank2058_tensor.mpl.gz) |
| ⟨5,24,28⟩ | **2128** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/5x24x28_m2128_Q.json.gz) · [TXT](../schemes/paired_blocks/5x24x28_2128.txt.gz) · [Maple](maple/paired_blocks/5x24x28_rank2128_tensor.mpl.gz) |
| ⟨5,24,32⟩ | **2433** | Z | balanced grouped blocks | [JSON](../schemes/paired_blocks/5x24x32_m2433_Z.json.gz) · [TXT](../schemes/paired_blocks/5x24x32_2433.txt.gz) · [Maple](maple/paired_blocks/5x24x32_rank2433_tensor.mpl.gz) |
| ⟨5,26,27⟩ | **2265** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/5x26x27_m2265_Q.json.gz) · [TXT](../schemes/paired_blocks/5x26x27_2265.txt.gz) · [Maple](maple/paired_blocks/5x26x27_rank2265_tensor.mpl.gz) |
| ⟨5,27,27⟩ | **2349** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/5x27x27_m2349_Q.json.gz) · [TXT](../schemes/paired_blocks/5x27x27_2349.txt.gz) · [Maple](maple/paired_blocks/5x27x27_rank2349_tensor.mpl.gz) |
| ⟨5,27,28⟩ | **2419** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/5x27x28_m2419_Q.json.gz) · [TXT](../schemes/paired_blocks/5x27x28_2419.txt.gz) · [Maple](maple/paired_blocks/5x27x28_rank2419_tensor.mpl.gz) |
| ⟨5,27,30⟩ | **2561** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/5x27x30_m2561_Q.json.gz) · [TXT](../schemes/paired_blocks/5x27x30_2561.txt.gz) · [Maple](maple/paired_blocks/5x27x30_rank2561_tensor.mpl.gz) |
| ⟨5,27,32⟩ | **2760** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/5x27x32_m2760_Q.json.gz) · [TXT](../schemes/paired_blocks/5x27x32_2760.txt.gz) · [Maple](maple/paired_blocks/5x27x32_rank2760_tensor.mpl.gz) |
| ⟨5,28,28⟩ | **2505** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/5x28x28_m2505_Q.json.gz) · [TXT](../schemes/paired_blocks/5x28x28_2505.txt.gz) · [Maple](maple/paired_blocks/5x28x28_rank2505_tensor.mpl.gz) |
| ⟨5,28,30⟩ | **2650** | Z | balanced grouped blocks | [JSON](../schemes/paired_blocks/5x28x30_m2650_Z.json.gz) · [TXT](../schemes/paired_blocks/5x28x30_2650.txt.gz) · [Maple](maple/paired_blocks/5x28x30_rank2650_tensor.mpl.gz) |
| ⟨5,28,31⟩ | **2763** | Q | elimination of factor pairs | [JSON](../schemes/paired_blocks/5x28x31_m2763_Q.json.gz) · [TXT](../schemes/paired_blocks/5x28x31_2763.txt.gz) · [Maple](maple/paired_blocks/5x28x31_rank2763_tensor.mpl.gz) |
| ⟨5,32,32⟩ | **3219** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/5x32x32_m3219_Q.json.gz) · [TXT](../schemes/paired_blocks/5x32x32_3219.txt.gz) · [Maple](maple/paired_blocks/5x32x32_rank3219_tensor.mpl.gz) |
| ⟨6,12,17⟩ | **770** | Q | elimination of factor pairs | [JSON](../schemes/paired_blocks/6x12x17_m770_Q.json.gz) · [TXT](../schemes/paired_blocks/6x12x17_770.txt.gz) · [Maple](maple/paired_blocks/6x12x17_rank770_tensor.mpl.gz) |
| ⟨6,14,20⟩ | **1063** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/6x14x20_m1063_Q.json.gz) · [TXT](../schemes/paired_blocks/6x14x20_1063.txt.gz) · [Maple](maple/paired_blocks/6x14x20_rank1063_tensor.mpl.gz) |
| ⟨6,14,27⟩ | **1400** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/6x14x27_m1400_Q.json.gz) · [TXT](../schemes/paired_blocks/6x14x27_1400.txt.gz) · [Maple](maple/paired_blocks/6x14x27_rank1400_tensor.mpl.gz) |
| ⟨6,15,17⟩ | **969** | Q | elimination of factor pairs | [JSON](../schemes/paired_blocks/6x15x17_m969_Q.json.gz) · [TXT](../schemes/paired_blocks/6x15x17_969.txt.gz) · [Maple](maple/paired_blocks/6x15x17_rank969_tensor.mpl.gz) |
| ⟨6,15,29⟩ | **1565** | Q | elimination of factor pairs | [JSON](../schemes/paired_blocks/6x15x29_m1565_Q.json.gz) · [TXT](../schemes/paired_blocks/6x15x29_1565.txt.gz) · [Maple](maple/paired_blocks/6x15x29_rank1565_tensor.mpl.gz) |
| ⟨6,16,19⟩ | **1146** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/6x16x19_m1146_Q.json.gz) · [TXT](../schemes/paired_blocks/6x16x19_1146.txt.gz) · [Maple](maple/paired_blocks/6x16x19_rank1146_tensor.mpl.gz) |
| ⟨6,16,32⟩ | **1842** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/6x16x32_m1842_Q.json.gz) · [TXT](../schemes/paired_blocks/6x16x32_1842.txt.gz) · [Maple](maple/paired_blocks/6x16x32_rank1842_tensor.mpl.gz) |
| ⟨6,17,20⟩ | **1289** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/6x17x20_m1289_Q.json.gz) · [TXT](../schemes/paired_blocks/6x17x20_1289.txt.gz) · [Maple](maple/paired_blocks/6x17x20_rank1289_tensor.mpl.gz) |
| ⟨6,22,22⟩ | **1784** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/6x22x22_m1784_Q.json.gz) · [TXT](../schemes/paired_blocks/6x22x22_1784.txt.gz) · [Maple](maple/paired_blocks/6x22x22_rank1784_tensor.mpl.gz) |
| ⟨6,24,29⟩ | **2467** | Q | elimination of factor pairs | [JSON](../schemes/paired_blocks/6x24x29_m2467_Q.json.gz) · [TXT](../schemes/paired_blocks/6x24x29_2467.txt.gz) · [Maple](maple/paired_blocks/6x24x29_rank2467_tensor.mpl.gz) |
| ⟨6,28,29⟩ | **2901** | Z | elimination of factor pairs | [JSON](../schemes/paired_blocks/6x28x29_m2901_Z.json.gz) · [TXT](../schemes/paired_blocks/6x28x29_2901.txt.gz) · [Maple](maple/paired_blocks/6x28x29_rank2901_tensor.mpl.gz) |
| ⟨7,9,19⟩ | **774** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/7x9x19_m774_Q.json.gz) · [TXT](../schemes/paired_blocks/7x9x19_774.txt.gz) · [Maple](maple/paired_blocks/7x9x19_rank774_tensor.mpl.gz) |
| ⟨7,11,20⟩ | **1005** | Q | elimination of factor pairs | [JSON](../schemes/paired_blocks/7x11x20_m1005_Q.json.gz) · [TXT](../schemes/paired_blocks/7x11x20_1005.txt.gz) · [Maple](maple/paired_blocks/7x11x20_rank1005_tensor.mpl.gz) |
| ⟨7,11,22⟩ | **1100** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/7x11x22_m1100_Q.json.gz) · [TXT](../schemes/paired_blocks/7x11x22_1100.txt.gz) · [Maple](maple/paired_blocks/7x11x22_rank1100_tensor.mpl.gz) |
| ⟨7,12,14⟩ | **764** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/7x12x14_m764_Q.json.gz) · [TXT](../schemes/paired_blocks/7x12x14_764.txt.gz) · [Maple](maple/paired_blocks/7x12x14_rank764_tensor.mpl.gz) |
| ⟨7,12,24⟩ | **1251** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/7x12x24_m1251_Q.json.gz) · [TXT](../schemes/paired_blocks/7x12x24_1251.txt.gz) · [Maple](maple/paired_blocks/7x12x24_rank1251_tensor.mpl.gz) |
| ⟨7,13,21⟩ | **1234** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/7x13x21_m1234_Q.json.gz) · [TXT](../schemes/paired_blocks/7x13x21_1234.txt.gz) · [Maple](maple/paired_blocks/7x13x21_rank1234_tensor.mpl.gz) |
| ⟨7,13,26⟩ | **1513** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/7x13x26_m1513_Q.json.gz) · [TXT](../schemes/paired_blocks/7x13x26_1513.txt.gz) · [Maple](maple/paired_blocks/7x13x26_rank1513_tensor.mpl.gz) |
| ⟨7,14,27⟩ | **1655** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/7x14x27_m1655_Q.json.gz) · [TXT](../schemes/paired_blocks/7x14x27_1655.txt.gz) · [Maple](maple/paired_blocks/7x14x27_rank1655_tensor.mpl.gz) |
| ⟨7,16,21⟩ | **1483** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/7x16x21_m1483_Q.json.gz) · [TXT](../schemes/paired_blocks/7x16x21_1483.txt.gz) · [Maple](maple/paired_blocks/7x16x21_rank1483_tensor.mpl.gz) |
| ⟨7,16,24⟩ | **1671** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/7x16x24_m1671_Q.json.gz) · [TXT](../schemes/paired_blocks/7x16x24_1671.txt.gz) · [Maple](maple/paired_blocks/7x16x24_rank1671_tensor.mpl.gz) |
| ⟨7,16,32⟩ | **2207** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/7x16x32_m2207_Q.json.gz) · [TXT](../schemes/paired_blocks/7x16x32_2207.txt.gz) · [Maple](maple/paired_blocks/7x16x32_rank2207_tensor.mpl.gz) |
| ⟨7,20,20⟩ | **1755** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/7x20x20_m1755_Q.json.gz) · [TXT](../schemes/paired_blocks/7x20x20_1755.txt.gz) · [Maple](maple/paired_blocks/7x20x20_rank1755_tensor.mpl.gz) |
| ⟨7,20,28⟩ | **2418** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/7x20x28_m2418_Q.json.gz) · [TXT](../schemes/paired_blocks/7x20x28_2418.txt.gz) · [Maple](maple/paired_blocks/7x20x28_rank2418_tensor.mpl.gz) |
| ⟨7,26,26⟩ | **2939** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/7x26x26_m2939_Q.json.gz) · [TXT](../schemes/paired_blocks/7x26x26_2939.txt.gz) · [Maple](maple/paired_blocks/7x26x26_rank2939_tensor.mpl.gz) |
| ⟨7,27,28⟩ | **3239** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/7x27x28_m3239_Q.json.gz) · [TXT](../schemes/paired_blocks/7x27x28_3239.txt.gz) · [Maple](maple/paired_blocks/7x27x28_rank3239_tensor.mpl.gz) |
| ⟨7,27,29⟩ | **3353** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/7x27x29_m3353_Q.json.gz) · [TXT](../schemes/paired_blocks/7x27x29_3353.txt.gz) · [Maple](maple/paired_blocks/7x27x29_rank3353_tensor.mpl.gz) |
| ⟨7,28,28⟩ | **3335** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/7x28x28_m3335_Q.json.gz) · [TXT](../schemes/paired_blocks/7x28x28_3335.txt.gz) · [Maple](maple/paired_blocks/7x28x28_rank3335_tensor.mpl.gz) |
| ⟨7,32,32⟩ | **4258** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/7x32x32_m4258_Q.json.gz) · [TXT](../schemes/paired_blocks/7x32x32_4258.txt.gz) · [Maple](maple/paired_blocks/7x32x32_rank4258_tensor.mpl.gz) |
| ⟨8,11,20⟩ | **1112** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/8x11x20_m1112_Q.json.gz) · [TXT](../schemes/paired_blocks/8x11x20_1112.txt.gz) · [Maple](maple/paired_blocks/8x11x20_rank1112_tensor.mpl.gz) |
| ⟨8,11,22⟩ | **1218** | Z | balanced grouped blocks | [JSON](../schemes/paired_blocks/8x11x22_m1218_Z.json.gz) · [TXT](../schemes/paired_blocks/8x11x22_1218.txt.gz) · [Maple](maple/paired_blocks/8x11x22_rank1218_tensor.mpl.gz) |
| ⟨8,11,23⟩ | **1266** | Z | balanced grouped blocks | [JSON](../schemes/paired_blocks/8x11x23_m1266_Z.json.gz) · [TXT](../schemes/paired_blocks/8x11x23_1266.txt.gz) · [Maple](maple/paired_blocks/8x11x23_rank1266_tensor.mpl.gz) |
| ⟨8,12,31⟩ | **1797** | Z | balanced grouped blocks | [JSON](../schemes/paired_blocks/8x12x31_m1797_Z.json.gz) · [TXT](../schemes/paired_blocks/8x12x31_1797.txt.gz) · [Maple](maple/paired_blocks/8x12x31_rank1797_tensor.mpl.gz) |
| ⟨8,14,19⟩ | **1344** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/8x14x19_m1344_Q.json.gz) · [TXT](../schemes/paired_blocks/8x14x19_1344.txt.gz) · [Maple](maple/paired_blocks/8x14x19_rank1344_tensor.mpl.gz) |
| ⟨8,14,26⟩ | **1779** | Q | elimination of factor pairs | [JSON](../schemes/paired_blocks/8x14x26_m1779_Q.json.gz) · [TXT](../schemes/paired_blocks/8x14x26_1779.txt.gz) · [Maple](maple/paired_blocks/8x14x26_rank1779_tensor.mpl.gz) |
| ⟨8,14,29⟩ | **1979** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/8x14x29_m1979_Q.json.gz) · [TXT](../schemes/paired_blocks/8x14x29_1979.txt.gz) · [Maple](maple/paired_blocks/8x14x29_rank1979_tensor.mpl.gz) |
| ⟨8,15,27⟩ | **1960** | Q | shortened grouped blocks | [JSON](../schemes/paired_blocks/8x15x27_m1960_Q.json.gz) · [TXT](../schemes/paired_blocks/8x15x27_1960.txt.gz) · [Maple](maple/paired_blocks/8x15x27_rank1960_tensor.mpl.gz) |
| ⟨8,16,22⟩ | **1696** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/8x16x22_m1696_Q.json.gz) · [TXT](../schemes/paired_blocks/8x16x22_1696.txt.gz) · [Maple](maple/paired_blocks/8x16x22_rank1696_tensor.mpl.gz) |
| ⟨8,16,31⟩ | **2366** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/8x16x31_m2366_Q.json.gz) · [TXT](../schemes/paired_blocks/8x16x31_2366.txt.gz) · [Maple](maple/paired_blocks/8x16x31_rank2366_tensor.mpl.gz) |
| ⟨8,19,27⟩ | **2456** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/8x19x27_m2456_Q.json.gz) · [TXT](../schemes/paired_blocks/8x19x27_2456.txt.gz) · [Maple](maple/paired_blocks/8x19x27_rank2456_tensor.mpl.gz) |
| ⟨8,19,29⟩ | **2654** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/8x19x29_m2654_Q.json.gz) · [TXT](../schemes/paired_blocks/8x19x29_2654.txt.gz) · [Maple](maple/paired_blocks/8x19x29_rank2654_tensor.mpl.gz) |
| ⟨8,19,32⟩ | **2914** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/8x19x32_m2914_Q.json.gz) · [TXT](../schemes/paired_blocks/8x19x32_2914.txt.gz) · [Maple](maple/paired_blocks/8x19x32_rank2914_tensor.mpl.gz) |
| ⟨8,20,31⟩ | **2951** | Q | elimination of factor pairs | [JSON](../schemes/paired_blocks/8x20x31_m2951_Q.json.gz) · [TXT](../schemes/paired_blocks/8x20x31_2951.txt.gz) · [Maple](maple/paired_blocks/8x20x31_rank2951_tensor.mpl.gz) |
| ⟨8,22,23⟩ | **2429** | Q | elimination of factor pairs | [JSON](../schemes/paired_blocks/8x22x23_m2429_Q.json.gz) · [TXT](../schemes/paired_blocks/8x22x23_2429.txt.gz) · [Maple](maple/paired_blocks/8x22x23_rank2429_tensor.mpl.gz) |
| ⟨8,24,28⟩ | **3119** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/8x24x28_m3119_Q.json.gz) · [TXT](../schemes/paired_blocks/8x24x28_3119.txt.gz) · [Maple](maple/paired_blocks/8x24x28_rank3119_tensor.mpl.gz) |
| ⟨8,28,28⟩ | **3598** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/8x28x28_m3598_Q.json.gz) · [TXT](../schemes/paired_blocks/8x28x28_3598.txt.gz) · [Maple](maple/paired_blocks/8x28x28_rank3598_tensor.mpl.gz) |
| ⟨9,9,23⟩ | **1133** | Q | elimination of factor pairs | [JSON](../schemes/paired_blocks/9x9x23_m1133_Q.json.gz) · [TXT](../schemes/paired_blocks/9x9x23_1133.txt.gz) · [Maple](maple/paired_blocks/9x9x23_rank1133_tensor.mpl.gz) |
| ⟨9,12,23⟩ | **1481** | Q | elimination of factor pairs | [JSON](../schemes/paired_blocks/9x12x23_m1481_Q.json.gz) · [TXT](../schemes/paired_blocks/9x12x23_1481.txt.gz) · [Maple](maple/paired_blocks/9x12x23_rank1481_tensor.mpl.gz) |
| ⟨9,15,29⟩ | **2268** | Q | elimination of factor pairs | [JSON](../schemes/paired_blocks/9x15x29_m2268_Q.json.gz) · [TXT](../schemes/paired_blocks/9x15x29_2268.txt.gz) · [Maple](maple/paired_blocks/9x15x29_rank2268_tensor.mpl.gz) |
| ⟨9,20,27⟩ | **2799** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/9x20x27_m2799_Q.json.gz) · [TXT](../schemes/paired_blocks/9x20x27_2799.txt.gz) · [Maple](maple/paired_blocks/9x20x27_rank2799_tensor.mpl.gz) |
| ⟨9,21,28⟩ | **3001** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/9x21x28_m3001_Q.json.gz) · [TXT](../schemes/paired_blocks/9x21x28_3001.txt.gz) · [Maple](maple/paired_blocks/9x21x28_rank3001_tensor.mpl.gz) |
| ⟨9,21,29⟩ | **3092** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/9x21x29_m3092_Q.json.gz) · [TXT](../schemes/paired_blocks/9x21x29_3092.txt.gz) · [Maple](maple/paired_blocks/9x21x29_rank3092_tensor.mpl.gz) |
| ⟨9,23,24⟩ | **2820** | Q | shortened grouped blocks | [JSON](../schemes/paired_blocks/9x23x24_m2820_Q.json.gz) · [TXT](../schemes/paired_blocks/9x23x24_2820.txt.gz) · [Maple](maple/paired_blocks/9x23x24_rank2820_tensor.mpl.gz) |
| ⟨9,23,29⟩ | **3431** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/9x23x29_m3431_Q.json.gz) · [TXT](../schemes/paired_blocks/9x23x29_3431.txt.gz) · [Maple](maple/paired_blocks/9x23x29_rank3431_tensor.mpl.gz) |
| ⟨9,23,30⟩ | **3484** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/9x23x30_m3484_Q.json.gz) · [TXT](../schemes/paired_blocks/9x23x30_3484.txt.gz) · [Maple](maple/paired_blocks/9x23x30_rank3484_tensor.mpl.gz) |
| ⟨9,23,32⟩ | **3791** | Q | sum of balanced blocks | [JSON](../schemes/paired_blocks/9x23x32_m3791_Q.json.gz) · [TXT](../schemes/paired_blocks/9x23x32_3791.txt.gz) · [Maple](maple/paired_blocks/9x23x32_rank3791_tensor.mpl.gz) |
| ⟨9,28,29⟩ | **4159** | ZT | balanced grouped blocks | [JSON](../schemes/paired_blocks/9x28x29_m4159_ZT.json.gz) · [TXT](../schemes/paired_blocks/9x28x29_4159.txt.gz) · [Maple](maple/paired_blocks/9x28x29_rank4159_tensor.mpl.gz) |
| ⟨9,29,30⟩ | **4440** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/9x29x30_m4440_Q.json.gz) · [TXT](../schemes/paired_blocks/9x29x30_4440.txt.gz) · [Maple](maple/paired_blocks/9x29x30_rank4440_tensor.mpl.gz) |
| ⟨9,29,31⟩ | **4634** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/9x29x31_m4634_Q.json.gz) · [TXT](../schemes/paired_blocks/9x29x31_4634.txt.gz) · [Maple](maple/paired_blocks/9x29x31_rank4634_tensor.mpl.gz) |
| ⟨9,29,32⟩ | **4756** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/9x29x32_m4756_Q.json.gz) · [TXT](../schemes/paired_blocks/9x29x32_4756.txt.gz) · [Maple](maple/paired_blocks/9x29x32_rank4756_tensor.mpl.gz) |
| ⟨9,30,31⟩ | **4717** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/9x30x31_m4717_Q.json.gz) · [TXT](../schemes/paired_blocks/9x30x31_4717.txt.gz) · [Maple](maple/paired_blocks/9x30x31_rank4717_tensor.mpl.gz) |
| ⟨10,13,20⟩ | **1626** | Z | balanced grouped blocks | [JSON](../schemes/paired_blocks/10x13x20_m1626_Z.json.gz) · [TXT](../schemes/paired_blocks/10x13x20_1626.txt.gz) · [Maple](maple/paired_blocks/10x13x20_rank1626_tensor.mpl.gz) |
| ⟨10,14,22⟩ | **1901** | Z | balanced grouped blocks | [JSON](../schemes/paired_blocks/10x14x22_m1901_Z.json.gz) · [TXT](../schemes/paired_blocks/10x14x22_1901.txt.gz) · [Maple](maple/paired_blocks/10x14x22_rank1901_tensor.mpl.gz) |
| ⟨10,14,28⟩ | **2357** | Z | balanced grouped blocks | [JSON](../schemes/paired_blocks/10x14x28_m2357_Z.json.gz) · [TXT](../schemes/paired_blocks/10x14x28_2357.txt.gz) · [Maple](maple/paired_blocks/10x14x28_rank2357_tensor.mpl.gz) |
| ⟨10,14,29⟩ | **2464** | Z | balanced grouped blocks | [JSON](../schemes/paired_blocks/10x14x29_m2464_Z.json.gz) · [TXT](../schemes/paired_blocks/10x14x29_2464.txt.gz) · [Maple](maple/paired_blocks/10x14x29_rank2464_tensor.mpl.gz) |
| ⟨10,14,32⟩ | **2678** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/10x14x32_m2678_Q.json.gz) · [TXT](../schemes/paired_blocks/10x14x32_2678.txt.gz) · [Maple](maple/paired_blocks/10x14x32_rank2678_tensor.mpl.gz) |
| ⟨10,15,19⟩ | **1743** | Z | balanced grouped blocks | [JSON](../schemes/paired_blocks/10x15x19_m1743_Z.json.gz) · [TXT](../schemes/paired_blocks/10x15x19_1743.txt.gz) · [Maple](maple/paired_blocks/10x15x19_rank1743_tensor.mpl.gz) |
| ⟨10,15,23⟩ | **2081** | Z | balanced grouped blocks | [JSON](../schemes/paired_blocks/10x15x23_m2081_Z.json.gz) · [TXT](../schemes/paired_blocks/10x15x23_2081.txt.gz) · [Maple](maple/paired_blocks/10x15x23_rank2081_tensor.mpl.gz) |
| ⟨10,16,23⟩ | **2231** | Z | balanced grouped blocks | [JSON](../schemes/paired_blocks/10x16x23_m2231_Z.json.gz) · [TXT](../schemes/paired_blocks/10x16x23_2231.txt.gz) · [Maple](maple/paired_blocks/10x16x23_rank2231_tensor.mpl.gz) |
| ⟨10,17,22⟩ | **2263** | ZT | balanced grouped blocks | [JSON](../schemes/paired_blocks/10x17x22_m2263_ZT.json.gz) · [TXT](../schemes/paired_blocks/10x17x22_2263.txt.gz) · [Maple](maple/paired_blocks/10x17x22_rank2263_tensor.mpl.gz) |
| ⟨10,17,27⟩ | **2748** | Z | balanced grouped blocks | [JSON](../schemes/paired_blocks/10x17x27_m2748_Z.json.gz) · [TXT](../schemes/paired_blocks/10x17x27_2748.txt.gz) · [Maple](maple/paired_blocks/10x17x27_rank2748_tensor.mpl.gz) |
| ⟨10,18,27⟩ | **2860** | Z | balanced grouped blocks | [JSON](../schemes/paired_blocks/10x18x27_m2860_Z.json.gz) · [TXT](../schemes/paired_blocks/10x18x27_2860.txt.gz) · [Maple](maple/paired_blocks/10x18x27_rank2860_tensor.mpl.gz) |
| ⟨10,18,29⟩ | **3060** | Z | balanced grouped blocks | [JSON](../schemes/paired_blocks/10x18x29_m3060_Z.json.gz) · [TXT](../schemes/paired_blocks/10x18x29_3060.txt.gz) · [Maple](maple/paired_blocks/10x18x29_rank3060_tensor.mpl.gz) |
| ⟨10,19,27⟩ | **3054** | Z | balanced grouped blocks | [JSON](../schemes/paired_blocks/10x19x27_m3054_Z.json.gz) · [TXT](../schemes/paired_blocks/10x19x27_3054.txt.gz) · [Maple](maple/paired_blocks/10x19x27_rank3054_tensor.mpl.gz) |
| ⟨10,19,28⟩ | **3159** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/10x19x28_m3159_Q.json.gz) · [TXT](../schemes/paired_blocks/10x19x28_3159.txt.gz) · [Maple](maple/paired_blocks/10x19x28_rank3159_tensor.mpl.gz) |
| ⟨10,20,23⟩ | **2742** | Z | balanced grouped blocks | [JSON](../schemes/paired_blocks/10x20x23_m2742_Z.json.gz) · [TXT](../schemes/paired_blocks/10x20x23_2742.txt.gz) · [Maple](maple/paired_blocks/10x20x23_rank2742_tensor.mpl.gz) |
| ⟨10,20,26⟩ | **3066** | Z | balanced grouped blocks | [JSON](../schemes/paired_blocks/10x20x26_m3066_Z.json.gz) · [TXT](../schemes/paired_blocks/10x20x26_3066.txt.gz) · [Maple](maple/paired_blocks/10x20x26_rank3066_tensor.mpl.gz) |
| ⟨10,20,31⟩ | **3607** | Z | elimination of factor pairs | [JSON](../schemes/paired_blocks/10x20x31_m3607_Z.json.gz) · [TXT](../schemes/paired_blocks/10x20x31_3607.txt.gz) · [Maple](maple/paired_blocks/10x20x31_rank3607_tensor.mpl.gz) |
| ⟨10,23,23⟩ | **3130** | Z | balanced grouped blocks | [JSON](../schemes/paired_blocks/10x23x23_m3130_Z.json.gz) · [TXT](../schemes/paired_blocks/10x23x23_3130.txt.gz) · [Maple](maple/paired_blocks/10x23x23_rank3130_tensor.mpl.gz) |
| ⟨10,23,27⟩ | **3628** | Z | balanced grouped blocks | [JSON](../schemes/paired_blocks/10x23x27_m3628_Z.json.gz) · [TXT](../schemes/paired_blocks/10x23x27_3628.txt.gz) · [Maple](maple/paired_blocks/10x23x27_rank3628_tensor.mpl.gz) |
| ⟨10,23,28⟩ | **3742** | Z | balanced grouped blocks | [JSON](../schemes/paired_blocks/10x23x28_m3742_Z.json.gz) · [TXT](../schemes/paired_blocks/10x23x28_3742.txt.gz) · [Maple](maple/paired_blocks/10x23x28_rank3742_tensor.mpl.gz) |
| ⟨10,23,31⟩ | **4132** | Z | balanced grouped blocks | [JSON](../schemes/paired_blocks/10x23x31_m4132_Z.json.gz) · [TXT](../schemes/paired_blocks/10x23x31_4132.txt.gz) · [Maple](maple/paired_blocks/10x23x31_rank4132_tensor.mpl.gz) |
| ⟨10,23,32⟩ | **4226** | Z | elimination of factor pairs | [JSON](../schemes/paired_blocks/10x23x32_m4226_Z.json.gz) · [TXT](../schemes/paired_blocks/10x23x32_4226.txt.gz) · [Maple](maple/paired_blocks/10x23x32_rank4226_tensor.mpl.gz) |
| ⟨10,24,31⟩ | **4257** | Z | elimination of factor pairs | [JSON](../schemes/paired_blocks/10x24x31_m4257_Z.json.gz) · [TXT](../schemes/paired_blocks/10x24x31_4257.txt.gz) · [Maple](maple/paired_blocks/10x24x31_rank4257_tensor.mpl.gz) |
| ⟨10,32,32⟩ | **5854** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/10x32x32_m5854_Q.json.gz) · [TXT](../schemes/paired_blocks/10x32x32_5854.txt.gz) · [Maple](maple/paired_blocks/10x32x32_rank5854_tensor.mpl.gz) |
| ⟨11,16,32⟩ | **3309** | Q | shortened grouped blocks | [JSON](../schemes/paired_blocks/11x16x32_m3309_Q.json.gz) · [TXT](../schemes/paired_blocks/11x16x32_3309.txt.gz) · [Maple](maple/paired_blocks/11x16x32_rank3309_tensor.mpl.gz) |
| ⟨12,16,31⟩ | **3393** | Q | shortened grouped blocks | [JSON](../schemes/paired_blocks/12x16x31_m3393_Q.json.gz) · [TXT](../schemes/paired_blocks/12x16x31_3393.txt.gz) · [Maple](maple/paired_blocks/12x16x31_rank3393_tensor.mpl.gz) |
| ⟨12,18,23⟩ | **2820** | Q | shortened grouped blocks | [JSON](../schemes/paired_blocks/12x18x23_m2820_Q.json.gz) · [TXT](../schemes/paired_blocks/12x18x23_2820.txt.gz) · [Maple](maple/paired_blocks/12x18x23_rank2820_tensor.mpl.gz) |
| ⟨12,21,29⟩ | **4090** | Q | elimination of factor pairs | [JSON](../schemes/paired_blocks/12x21x29_m4090_Q.json.gz) · [TXT](../schemes/paired_blocks/12x21x29_4090.txt.gz) · [Maple](maple/paired_blocks/12x21x29_rank4090_tensor.mpl.gz) |
| ⟨12,28,29⟩ | **5424** | Q | block sum after reduction | [JSON](../schemes/paired_blocks/12x28x29_m5424_Q.json.gz) · [TXT](../schemes/paired_blocks/12x28x29_5424.txt.gz) · [Maple](maple/paired_blocks/12x28x29_rank5424_tensor.mpl.gz) |
| ⟨14,15,22⟩ | **2760** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/14x15x22_m2760_Q.json.gz) · [TXT](../schemes/paired_blocks/14x15x22_2760.txt.gz) · [Maple](maple/paired_blocks/14x15x22_rank2760_tensor.mpl.gz) |
| ⟨14,20,23⟩ | **3733** | Z | elimination of factor pairs | [JSON](../schemes/paired_blocks/14x20x23_m3733_Z.json.gz) · [TXT](../schemes/paired_blocks/14x20x23_3733.txt.gz) · [Maple](maple/paired_blocks/14x20x23_rank3733_tensor.mpl.gz) |
| ⟨14,28,28⟩ | **6214** | Q | aligned block factors | [JSON](../schemes/paired_blocks/14x28x28_m6214_Q.json.gz) · [TXT](../schemes/paired_blocks/14x28x28_6214.txt.gz) · [Maple](maple/paired_blocks/14x28x28_rank6214_tensor.mpl.gz) |
| ⟨15,18,23⟩ | **3492** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/15x18x23_m3492_Q.json.gz) · [TXT](../schemes/paired_blocks/15x18x23_3492.txt.gz) · [Maple](maple/paired_blocks/15x18x23_rank3492_tensor.mpl.gz) |
| ⟨15,24,29⟩ | **5671** | Q | elimination of factor pairs | [JSON](../schemes/paired_blocks/15x24x29_m5671_Q.json.gz) · [TXT](../schemes/paired_blocks/15x24x29_5671.txt.gz) · [Maple](maple/paired_blocks/15x24x29_rank5671_tensor.mpl.gz) |
| ⟨17,27,28⟩ | **7107** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/17x27x28_m7107_Q.json.gz) · [TXT](../schemes/paired_blocks/17x27x28_7107.txt.gz) · [Maple](maple/paired_blocks/17x27x28_rank7107_tensor.mpl.gz) |
| ⟨17,28,28⟩ | **7388** | Q | aligned block factors | [JSON](../schemes/paired_blocks/17x28x28_m7388_Q.json.gz) · [TXT](../schemes/paired_blocks/17x28x28_7388.txt.gz) · [Maple](maple/paired_blocks/17x28x28_rank7388_tensor.mpl.gz) |
| ⟨18,20,28⟩ | **5512** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/18x20x28_m5512_Q.json.gz) · [TXT](../schemes/paired_blocks/18x20x28_5512.txt.gz) · [Maple](maple/paired_blocks/18x20x28_rank5512_tensor.mpl.gz) |
| ⟨18,21,28⟩ | **5759** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/18x21x28_m5759_Q.json.gz) · [TXT](../schemes/paired_blocks/18x21x28_5759.txt.gz) · [Maple](maple/paired_blocks/18x21x28_rank5759_tensor.mpl.gz) |
| ⟨18,25,28⟩ | **6911** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/18x25x28_m6911_Q.json.gz) · [TXT](../schemes/paired_blocks/18x25x28_6911.txt.gz) · [Maple](maple/paired_blocks/18x25x28_rank6911_tensor.mpl.gz) |
| ⟨18,29,32⟩ | **8915** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/18x29x32_m8915_Q.json.gz) · [TXT](../schemes/paired_blocks/18x29x32_8915.txt.gz) · [Maple](maple/paired_blocks/18x29x32_rank8915_tensor.mpl.gz) |
| ⟨19,21,24⟩ | **5157** | Q | sum of balanced blocks | [JSON](../schemes/paired_blocks/19x21x24_m5157_Q.json.gz) · [TXT](../schemes/paired_blocks/19x21x24_5157.txt.gz) · [Maple](maple/paired_blocks/19x21x24_rank5157_tensor.mpl.gz) |
| ⟨19,21,25⟩ | **5387** | Q | sum of balanced blocks | [JSON](../schemes/paired_blocks/19x21x25_m5387_Q.json.gz) · [TXT](../schemes/paired_blocks/19x21x25_5387.txt.gz) · [Maple](maple/paired_blocks/19x21x25_rank5387_tensor.mpl.gz) |
| ⟨19,24,27⟩ | **6792** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/19x24x27_m6792_Q.json.gz) · [TXT](../schemes/paired_blocks/19x24x27_6792.txt.gz) · [Maple](maple/paired_blocks/19x24x27_rank6792_tensor.mpl.gz) |
| ⟨19,25,25⟩ | **6611** | Q | sum of balanced blocks | [JSON](../schemes/paired_blocks/19x25x25_m6611_Q.json.gz) · [TXT](../schemes/paired_blocks/19x25x25_6611.txt.gz) · [Maple](maple/paired_blocks/19x25x25_rank6611_tensor.mpl.gz) |
| ⟨19,25,27⟩ | **7133** | Q | block sum after reduction | [JSON](../schemes/paired_blocks/19x25x27_m7133_Q.json.gz) · [TXT](../schemes/paired_blocks/19x25x27_7133.txt.gz) · [Maple](maple/paired_blocks/19x25x27_rank7133_tensor.mpl.gz) |
| ⟨19,25,30⟩ | **7841** | Q | block sum after reduction | [JSON](../schemes/paired_blocks/19x25x30_m7841_Q.json.gz) · [TXT](../schemes/paired_blocks/19x25x30_7841.txt.gz) · [Maple](maple/paired_blocks/19x25x30_rank7841_tensor.mpl.gz) |
| ⟨19,26,27⟩ | **7399** | Q | block sum after reduction | [JSON](../schemes/paired_blocks/19x26x27_m7399_Q.json.gz) · [TXT](../schemes/paired_blocks/19x26x27_7399.txt.gz) · [Maple](maple/paired_blocks/19x26x27_rank7399_tensor.mpl.gz) |
| ⟨19,26,28⟩ | **7647** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/19x26x28_m7647_Q.json.gz) · [TXT](../schemes/paired_blocks/19x26x28_7647.txt.gz) · [Maple](maple/paired_blocks/19x26x28_rank7647_tensor.mpl.gz) |
| ⟨19,27,28⟩ | **7880** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/19x27x28_m7880_Q.json.gz) · [TXT](../schemes/paired_blocks/19x27x28_7880.txt.gz) · [Maple](maple/paired_blocks/19x27x28_rank7880_tensor.mpl.gz) |
| ⟨19,27,32⟩ | **8824** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/19x27x32_m8824_Q.json.gz) · [TXT](../schemes/paired_blocks/19x27x32_8824.txt.gz) · [Maple](maple/paired_blocks/19x27x32_rank8824_tensor.mpl.gz) |
| ⟨19,28,29⟩ | **8538** | Q | elimination of factor pairs | [JSON](../schemes/paired_blocks/19x28x29_m8538_Q.json.gz) · [TXT](../schemes/paired_blocks/19x28x29_8538.txt.gz) · [Maple](maple/paired_blocks/19x28x29_rank8538_tensor.mpl.gz) |
| ⟨20,26,32⟩ | **9011** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/20x26x32_m9011_Q.json.gz) · [TXT](../schemes/paired_blocks/20x26x32_9011.txt.gz) · [Maple](maple/paired_blocks/20x26x32_rank9011_tensor.mpl.gz) |
| ⟨20,27,29⟩ | **8503** | Q | block sum after reduction | [JSON](../schemes/paired_blocks/20x27x29_m8503_Q.json.gz) · [TXT](../schemes/paired_blocks/20x27x29_8503.txt.gz) · [Maple](maple/paired_blocks/20x27x29_rank8503_tensor.mpl.gz) |
| ⟨20,27,31⟩ | **9046** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/20x27x31_m9046_Q.json.gz) · [TXT](../schemes/paired_blocks/20x27x31_9046.txt.gz) · [Maple](maple/paired_blocks/20x27x31_rank9046_tensor.mpl.gz) |
| ⟨21,27,32⟩ | **9621** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/21x27x32_m9621_Q.json.gz) · [TXT](../schemes/paired_blocks/21x27x32_9621.txt.gz) · [Maple](maple/paired_blocks/21x27x32_rank9621_tensor.mpl.gz) |
| ⟨21,29,32⟩ | **10426** | Q | block sum after reduction | [JSON](../schemes/paired_blocks/21x29x32_m10426_Q.json.gz) · [TXT](../schemes/paired_blocks/21x29x32_10426.txt.gz) · [Maple](maple/paired_blocks/21x29x32_rank10426_tensor.mpl.gz) |
| ⟨21,30,30⟩ | **10070** | Q | balanced grouped blocks | [JSON](../schemes/paired_blocks/21x30x30_m10070_Q.json.gz) · [TXT](../schemes/paired_blocks/21x30x30_10070.txt.gz) · [Maple](maple/paired_blocks/21x30x30_rank10070_tensor.mpl.gz) |
| ⟨22,22,28⟩ | **6914** | Q | block sum after reduction | [JSON](../schemes/paired_blocks/22x22x28_m6914_Q.json.gz) · [TXT](../schemes/paired_blocks/22x22x28_6914.txt.gz) · [Maple](maple/paired_blocks/22x22x28_rank6914_tensor.mpl.gz) |
| ⟨22,22,29⟩ | **7197** | Q | block sum after reduction | [JSON](../schemes/paired_blocks/22x22x29_m7197_Q.json.gz) · [TXT](../schemes/paired_blocks/22x22x29_7197.txt.gz) · [Maple](maple/paired_blocks/22x22x29_rank7197_tensor.mpl.gz) |
| ⟨22,23,30⟩ | **7842** | Q | block sum after reduction | [JSON](../schemes/paired_blocks/22x23x30_m7842_Q.json.gz) · [TXT](../schemes/paired_blocks/22x23x30_7842.txt.gz) · [Maple](maple/paired_blocks/22x23x30_rank7842_tensor.mpl.gz) |
| ⟨22,28,31⟩ | **10106** | Q | block sum after reduction | [JSON](../schemes/paired_blocks/22x28x31_m10106_Q.json.gz) · [TXT](../schemes/paired_blocks/22x28x31_10106.txt.gz) · [Maple](maple/paired_blocks/22x28x31_rank10106_tensor.mpl.gz) |
| ⟨22,29,30⟩ | **10182** | Q | block sum after reduction | [JSON](../schemes/paired_blocks/22x29x30_m10182_Q.json.gz) · [TXT](../schemes/paired_blocks/22x29x30_10182.txt.gz) · [Maple](maple/paired_blocks/22x29x30_rank10182_tensor.mpl.gz) |
| ⟨22,30,32⟩ | **11200** | Q | block sum after reduction | [JSON](../schemes/paired_blocks/22x30x32_m11200_Q.json.gz) · [TXT](../schemes/paired_blocks/22x30x32_11200.txt.gz) · [Maple](maple/paired_blocks/22x30x32_rank11200_tensor.mpl.gz) |
| ⟨24,29,30⟩ | **10708** | Q | block sum after reduction | [JSON](../schemes/paired_blocks/24x29x30_m10708_Q.json.gz) · [TXT](../schemes/paired_blocks/24x29x30_10708.txt.gz) · [Maple](maple/paired_blocks/24x29x30_rank10708_tensor.mpl.gz) |

## Four-edge cycle

[Construction notes](../construction/block_reductions/README.md#four-edge-cycle)

| Format | Products | Class | Method | Coefficients |
|---|---:|---|---|---|
| ⟨4,4,4⟩ | **48** | Q | four-edge cycle | [JSON](../schemes/4x4x4_m48_Q.json.gz) · [TXT](../schemes/4x4x4_48.txt.gz) · [Maple](maple/4x4x4_rank48_tensor.mpl.gz) |

## Shared directions

[Construction notes](../construction/block_reductions/README.md#shared-directions)

| Format | Products | Class | Method | Coefficients |
|---|---:|---|---|---|
| ⟨7,8,43⟩ | **1574** | Q | shared directions | [JSON](../schemes/balanced/7x8x43_m1574_Q.json.gz) · [TXT](../schemes/balanced/7x8x43_1574.txt.gz) · [Maple](maple/balanced/7x8x43_rank1574_tensor.mpl.gz) |
| ⟨7,17,40⟩ | **2950** | Q | shared directions | [JSON](../schemes/balanced/7x17x40_m2950_Q.json.gz) · [TXT](../schemes/balanced/7x17x40_2950.txt.gz) · [Maple](maple/balanced/7x17x40_rank2950_tensor.mpl.gz) |
| ⟨13,14,27⟩ | **2930** | Q | shared directions | [JSON](../schemes/balanced/13x14x27_m2930_Q.json.gz) · [TXT](../schemes/balanced/13x14x27_2930.txt.gz) · [Maple](maple/balanced/13x14x27_rank2930_tensor.mpl.gz) |
| ⟨13,15,33⟩ | **3739** | Q | shared directions | [JSON](../schemes/balanced/13x15x33_m3739_Q.json.gz) · [TXT](../schemes/balanced/13x15x33_3739.txt.gz) · [Maple](maple/balanced/13x15x33_rank3739_tensor.mpl.gz) |
| ⟨13,16,33⟩ | **3985** | Q | shared directions | [JSON](../schemes/balanced/13x16x33_m3985_Q.json.gz) · [TXT](../schemes/balanced/13x16x33_3985.txt.gz) · [Maple](maple/balanced/13x16x33_rank3985_tensor.mpl.gz) |
| ⟨13,16,37⟩ | **4462** | Q | shared directions | [JSON](../schemes/balanced/13x16x37_m4462_Q.json.gz) · [TXT](../schemes/balanced/13x16x37_4462.txt.gz) · [Maple](maple/balanced/13x16x37_rank4462_tensor.mpl.gz) |
| ⟨13,16,39⟩ | **4709** | Q | shared directions | [JSON](../schemes/balanced/13x16x39_m4709_Q.json.gz) · [TXT](../schemes/balanced/13x16x39_4709.txt.gz) · [Maple](maple/balanced/13x16x39_rank4709_tensor.mpl.gz) |
| ⟨14,15,33⟩ | **3974** | Q | shared directions | [JSON](../schemes/balanced/14x15x33_m3974_Q.json.gz) · [TXT](../schemes/balanced/14x15x33_3974.txt.gz) · [Maple](maple/balanced/14x15x33_rank3974_tensor.mpl.gz) |
| ⟨14,15,39⟩ | **4737** | Q | shared directions | [JSON](../schemes/balanced/14x15x39_m4737_Q.json.gz) · [TXT](../schemes/balanced/14x15x39_4737.txt.gz) · [Maple](maple/balanced/14x15x39_rank4737_tensor.mpl.gz) |
| ⟨15,16,35⟩ | **4715** | Q | shared directions | [JSON](../schemes/balanced/15x16x35_m4715_Q.json.gz) · [TXT](../schemes/balanced/15x16x35_4715.txt.gz) · [Maple](maple/balanced/15x16x35_rank4715_tensor.mpl.gz) |
| ⟨16,17,45⟩ | **6769** | Q | shared directions | [JSON](../schemes/balanced/16x17x45_m6769_Q.json.gz) · [TXT](../schemes/balanced/16x17x45_6769.txt.gz) · [Maple](maple/balanced/16x17x45_rank6769_tensor.mpl.gz) |
| ⟨17,22,26⟩ | **5484** | Q | shared directions | [JSON](../schemes/balanced/17x22x26_m5484_Q.json.gz) · [TXT](../schemes/balanced/17x22x26_5484.txt.gz) · [Maple](maple/balanced/17x22x26_rank5484_tensor.mpl.gz) |

## LITA restrictions and sums

[Construction notes](../construction/block_reductions/README.md#restrictions-and-sums)

| Format | Products | Class | Method | Coefficients |
|---|---:|---|---|---|
| ⟨17,19,19⟩ | **3322** | Q | LITA restriction | [JSON](../schemes/balanced/17x19x19_m3322_Q.json.gz) · [TXT](../schemes/balanced/17x19x19_3322.txt.gz) · [Maple](maple/balanced/17x19x19_rank3322_tensor.mpl.gz) |
| ⟨17,20,20⟩ | **3751** | Q | LITA and pair elimination | [JSON](../schemes/balanced/17x20x20_m3751_Q.json.gz) · [TXT](../schemes/balanced/17x20x20_3751.txt.gz) · [Maple](maple/balanced/17x20x20_rank3751_tensor.mpl.gz) |
| ⟨18,19,19⟩ | **3416** | Q | LITA restriction | [JSON](../schemes/balanced/18x19x19_m3416_Q.json.gz) · [TXT](../schemes/balanced/18x19x19_3416.txt.gz) · [Maple](maple/balanced/18x19x19_rank3416_tensor.mpl.gz) |
| ⟨19,19,34⟩ | **6644** | Q | sum of restricted blocks | [JSON](../schemes/balanced/19x19x34_m6644_Q.json.gz) · [TXT](../schemes/balanced/19x19x34_6644.txt.gz) · [Maple](maple/balanced/19x19x34_rank6644_tensor.mpl.gz) |
| ⟨19,19,35⟩ | **6738** | Q | sum of restricted blocks | [JSON](../schemes/balanced/19x19x35_m6738_Q.json.gz) · [TXT](../schemes/balanced/19x19x35_6738.txt.gz) · [Maple](maple/balanced/19x19x35_rank6738_tensor.mpl.gz) |
| ⟨19,21,21⟩ | **4358** | Q | LITA restriction | [JSON](../schemes/balanced/19x21x21_m4358_Q.json.gz) · [TXT](../schemes/balanced/19x21x21_4358.txt.gz) · [Maple](maple/balanced/19x21x21_rank4358_tensor.mpl.gz) |
| ⟨19,22,22⟩ | **4874** | Q | LITA and pair elimination | [JSON](../schemes/balanced/19x22x22_m4874_Q.json.gz) · [TXT](../schemes/balanced/19x22x22_4874.txt.gz) · [Maple](maple/balanced/19x22x22_rank4874_tensor.mpl.gz) |
| ⟨19,22,28⟩ | **6432** | Q | sum of restricted blocks | [JSON](../schemes/balanced/19x22x28_m6432_Q.json.gz) · [TXT](../schemes/balanced/19x22x28_6432.txt.gz) · [Maple](maple/balanced/19x22x28_rank6432_tensor.mpl.gz) |
| ⟨21,23,23⟩ | **5586** | Q | LITA restriction | [JSON](../schemes/balanced/21x23x23_m5586_Q.json.gz) · [TXT](../schemes/balanced/21x23x23_5586.txt.gz) · [Maple](maple/balanced/21x23x23_rank5586_tensor.mpl.gz) |
| ⟨21,24,24⟩ | **6197** | Q | LITA and pair elimination | [JSON](../schemes/balanced/21x24x24_m6197_Q.json.gz) · [TXT](../schemes/balanced/21x24x24_6197.txt.gz) · [Maple](maple/balanced/21x24x24_rank6197_tensor.mpl.gz) |
| ⟨21,24,30⟩ | **7997** | Q | sum of restricted blocks | [JSON](../schemes/balanced/21x24x30_m7997_Q.json.gz) · [TXT](../schemes/balanced/21x24x30_7997.txt.gz) · [Maple](maple/balanced/21x24x30_rank7997_tensor.mpl.gz) |
| ⟨21,24,33⟩ | **8717** | Q | sum of restricted blocks | [JSON](../schemes/balanced/21x24x33_m8717_Q.json.gz) · [TXT](../schemes/balanced/21x24x33_8717.txt.gz) · [Maple](maple/balanced/21x24x33_rank8717_tensor.mpl.gz) |
| ⟨21,26,26⟩ | **7510** | Q | LITA restriction | [JSON](../schemes/balanced/21x26x26_m7510_Q.json.gz) · [TXT](../schemes/balanced/21x26x26_7510.txt.gz) · [Maple](maple/balanced/21x26x26_rank7510_tensor.mpl.gz) |
| ⟨22,22,30⟩ | **7472** | Q | sum of restricted blocks | [JSON](../schemes/balanced/22x22x30_m7472_Q.json.gz) · [TXT](../schemes/balanced/22x22x30_7472.txt.gz) · [Maple](maple/balanced/22x22x30_rank7472_tensor.mpl.gz) |
| ⟨23,25,25⟩ | **7022** | Q | LITA restriction | [JSON](../schemes/balanced/23x25x25_m7022_Q.json.gz) · [TXT](../schemes/balanced/23x25x25_7022.txt.gz) · [Maple](maple/balanced/23x25x25_rank7022_tensor.mpl.gz) |
| ⟨23,26,26⟩ | **7736** | Q | LITA and pair elimination | [JSON](../schemes/balanced/23x26x26_m7736_Q.json.gz) · [TXT](../schemes/balanced/23x26x26_7736.txt.gz) · [Maple](maple/balanced/23x26x26_rank7736_tensor.mpl.gz) |
| ⟨23,26,29⟩ | **9008** | Q | sum of restricted blocks | [JSON](../schemes/balanced/23x26x29_m9008_Q.json.gz) · [TXT](../schemes/balanced/23x26x29_9008.txt.gz) · [Maple](maple/balanced/23x26x29_rank9008_tensor.mpl.gz) |
| ⟨23,26,35⟩ | **10822** | Q | sum of restricted blocks | [JSON](../schemes/balanced/23x26x35_m10822_Q.json.gz) · [TXT](../schemes/balanced/23x26x35_10822.txt.gz) · [Maple](maple/balanced/23x26x35_rank10822_tensor.mpl.gz) |
| ⟨23,28,28⟩ | **9265** | Q | LITA restriction | [JSON](../schemes/balanced/23x28x28_m9265_Q.json.gz) · [TXT](../schemes/balanced/23x28x28_9265.txt.gz) · [Maple](maple/balanced/23x28x28_rank9265_tensor.mpl.gz) |
| ⟨25,26,34⟩ | **11030** | Q | sum of restricted blocks | [JSON](../schemes/balanced/25x26x34_m11030_Q.json.gz) · [TXT](../schemes/balanced/25x26x34_11030.txt.gz) · [Maple](maple/balanced/25x26x34_rank11030_tensor.mpl.gz) |
| ⟨25,27,27⟩ | **8682** | Q | LITA restriction | [JSON](../schemes/balanced/25x27x27_m8682_Q.json.gz) · [TXT](../schemes/balanced/25x27x27_8682.txt.gz) · [Maple](maple/balanced/25x27x27_rank8682_tensor.mpl.gz) |
| ⟨25,27,33⟩ | **11119** | Q | sum of restricted blocks | [JSON](../schemes/balanced/25x27x33_m11119_Q.json.gz) · [TXT](../schemes/balanced/25x27x33_11119.txt.gz) · [Maple](maple/balanced/25x27x33_rank11119_tensor.mpl.gz) |
| ⟨25,27,36⟩ | **12080** | Q | sum of restricted blocks | [JSON](../schemes/balanced/25x27x36_m12080_Q.json.gz) · [TXT](../schemes/balanced/25x27x36_12080.txt.gz) · [Maple](maple/balanced/25x27x36_rank12080_tensor.mpl.gz) |
| ⟨25,28,28⟩ | **9507** | Q | LITA and pair elimination | [JSON](../schemes/balanced/25x28x28_m9507_Q.json.gz) · [TXT](../schemes/balanced/25x28x28_9507.txt.gz) · [Maple](maple/balanced/25x28x28_rank9507_tensor.mpl.gz) |
| ⟨25,30,30⟩ | **11268** | Q | LITA restriction | [JSON](../schemes/balanced/25x30x30_m11268_Q.json.gz) · [TXT](../schemes/balanced/25x30x30_11268.txt.gz) · [Maple](maple/balanced/25x30x30_rank11268_tensor.mpl.gz) |
| ⟨25,31,36⟩ | **14289** | Q | sum of restricted blocks | [JSON](../schemes/balanced/25x31x36_m14289_Q.json.gz) · [TXT](../schemes/balanced/25x31x36_14289.txt.gz) · [Maple](maple/balanced/25x31x36_rank14289_tensor.mpl.gz) |
| ⟨27,29,29⟩ | **10582** | Q | LITA restriction | [JSON](../schemes/balanced/27x29x29_m10582_Q.json.gz) · [TXT](../schemes/balanced/27x29x29_10582.txt.gz) · [Maple](maple/balanced/27x29x29_rank10582_tensor.mpl.gz) |
| ⟨27,29,35⟩ | **13370** | Q | sum of restricted blocks | [JSON](../schemes/balanced/27x29x35_m13370_Q.json.gz) · [TXT](../schemes/balanced/27x29x35_13370.txt.gz) · [Maple](maple/balanced/27x29x35_rank13370_tensor.mpl.gz) |
| ⟨27,30,30⟩ | **11526** | Q | LITA and pair elimination | [JSON](../schemes/balanced/27x30x30_m11526_Q.json.gz) · [TXT](../schemes/balanced/27x30x30_11526.txt.gz) · [Maple](maple/balanced/27x30x30_rank11526_tensor.mpl.gz) |
| ⟨27,30,36⟩ | **14366** | Q | sum of restricted blocks | [JSON](../schemes/balanced/27x30x36_m14366_Q.json.gz) · [TXT](../schemes/balanced/27x30x36_14366.txt.gz) · [Maple](maple/balanced/27x30x36_rank14366_tensor.mpl.gz) |
| ⟨27,32,32⟩ | **13535** | Q | LITA restriction | [JSON](../schemes/balanced/27x32x32_m13535_Q.json.gz) · [TXT](../schemes/balanced/27x32x32_13535.txt.gz) · [Maple](maple/balanced/27x32x32_rank13535_tensor.mpl.gz) |
| ⟨29,31,31⟩ | **12738** | Q | LITA restriction | [JSON](../schemes/balanced/29x31x31_m12738_Q.json.gz) · [TXT](../schemes/balanced/29x31x31_12738.txt.gz) · [Maple](maple/balanced/29x31x31_rank12738_tensor.mpl.gz) |
| ⟨29,32,32⟩ | **13809** | Q | LITA and pair elimination | [JSON](../schemes/balanced/29x32x32_m13809_Q.json.gz) · [TXT](../schemes/balanced/29x32x32_13809.txt.gz) · [Maple](maple/balanced/29x32x32_rank13809_tensor.mpl.gz) |
| ⟨29,32,33⟩ | **14737** | Q | sum of restricted blocks | [JSON](../schemes/balanced/29x32x33_m14737_Q.json.gz) · [TXT](../schemes/balanced/29x32x33_14737.txt.gz) · [Maple](maple/balanced/29x32x33_rank14737_tensor.mpl.gz) |

## Block reductions and refinements

[Construction notes](../construction/block_reductions/README.md#coefficient-refinements)

| Format | Products | Class | Method | Coefficients |
|---|---:|---|---|---|
| ⟨5,6,13⟩ | **270** | ZT | coefficient refinement | [JSON](../schemes/reduced/5x6x13_m270_ZT.json.gz) · [TXT](../schemes/reduced/5x6x13_270.txt.gz) · [Maple](maple/reduced/5x6x13_rank270_tensor.mpl.gz) |
| ⟨5,13,27⟩ | **1161** | Q | grouped block reduction | [JSON](../schemes/balanced/5x13x27_m1161_Q.json.gz) · [TXT](../schemes/balanced/5x13x27_1161.txt.gz) · [Maple](maple/balanced/5x13x27_rank1161_tensor.mpl.gz) |
| ⟨6,8,16⟩ | **504** | Q | coefficient refinement | [JSON](../schemes/balanced/6x8x16_m504_Q.json.gz) · [TXT](../schemes/balanced/6x8x16_504.txt.gz) · [Maple](maple/balanced/6x8x16_rank504_tensor.mpl.gz) |
| ⟨6,16,33⟩ | **1892** | Q | block simplification | [JSON](../schemes/balanced/6x16x33_m1892_Q.json.gz) · [TXT](../schemes/balanced/6x16x33_1892.txt.gz) · [Maple](maple/balanced/6x16x33_rank1892_tensor.mpl.gz) |
| ⟨6,16,34⟩ | **1988** | Q | block simplification | [JSON](../schemes/balanced/6x16x34_m1988_Q.json.gz) · [TXT](../schemes/balanced/6x16x34_1988.txt.gz) · [Maple](maple/balanced/6x16x34_rank1988_tensor.mpl.gz) |
| ⟨6,16,36⟩ | **2055** | Q | block simplification | [JSON](../schemes/balanced/6x16x36_m2055_Q.json.gz) · [TXT](../schemes/balanced/6x16x36_2055.txt.gz) · [Maple](maple/balanced/6x16x36_rank2055_tensor.mpl.gz) |
| ⟨6,21,29⟩ | **2155** | Q | grouped block reduction | [JSON](../schemes/balanced/6x21x29_m2155_Q.json.gz) · [TXT](../schemes/balanced/6x21x29_2155.txt.gz) · [Maple](maple/balanced/6x21x29_rank2155_tensor.mpl.gz) |
| ⟨6,27,29⟩ | **2788** | Q | grouped block reduction | [JSON](../schemes/balanced/6x27x29_m2788_Q.json.gz) · [TXT](../schemes/balanced/6x27x29_2788.txt.gz) · [Maple](maple/balanced/6x27x29_rank2788_tensor.mpl.gz) |
| ⟨7,13,27⟩ | **1546** | Q | grouped block reduction | [JSON](../schemes/balanced/7x13x27_m1546_Q.json.gz) · [TXT](../schemes/balanced/7x13x27_1546.txt.gz) · [Maple](maple/balanced/7x13x27_rank1546_tensor.mpl.gz) |
| ⟨8,8,13⟩ | **552** | Q | coefficient refinement | [JSON](../schemes/balanced/8x8x13_m552_Q.json.gz) · [TXT](../schemes/balanced/8x8x13_552.txt.gz) · [Maple](maple/balanced/8x8x13_rank552_tensor.mpl.gz) |
| ⟨8,9,33⟩ | **1470** | Q | block simplification | [JSON](../schemes/balanced/8x9x33_m1470_Q.json.gz) · [TXT](../schemes/balanced/8x9x33_1470.txt.gz) · [Maple](maple/balanced/8x9x33_rank1470_tensor.mpl.gz) |
| ⟨8,10,33⟩ | **1648** | Q | grouped block reduction | [JSON](../schemes/balanced/8x10x33_m1648_Q.json.gz) · [TXT](../schemes/balanced/8x10x33_1648.txt.gz) · [Maple](maple/balanced/8x10x33_rank1648_tensor.mpl.gz) |
| ⟨8,10,35⟩ | **1747** | Q | grouped block reduction | [JSON](../schemes/balanced/8x10x35_m1747_Q.json.gz) · [TXT](../schemes/balanced/8x10x35_1747.txt.gz) · [Maple](maple/balanced/8x10x35_rank1747_tensor.mpl.gz) |
| ⟨8,11,18⟩ | **990** | Q | block simplification | [JSON](../schemes/balanced/8x11x18_m990_Q.json.gz) · [TXT](../schemes/balanced/8x11x18_990.txt.gz) · [Maple](maple/balanced/8x11x18_rank990_tensor.mpl.gz) |
| ⟨8,12,33⟩ | **1892** | Q | block simplification | [JSON](../schemes/balanced/8x12x33_m1892_Q.json.gz) · [TXT](../schemes/balanced/8x12x33_1892.txt.gz) · [Maple](maple/balanced/8x12x33_rank1892_tensor.mpl.gz) |
| ⟨8,12,36⟩ | **2070** | Q | block simplification | [JSON](../schemes/balanced/8x12x36_m2070_Q.json.gz) · [TXT](../schemes/balanced/8x12x36_2070.txt.gz) · [Maple](maple/balanced/8x12x36_rank2070_tensor.mpl.gz) |
| ⟨8,14,18⟩ | **1251** | Q | block simplification | [JSON](../schemes/balanced/8x14x18_m1251_Q.json.gz) · [TXT](../schemes/balanced/8x14x18_1251.txt.gz) · [Maple](maple/balanced/8x14x18_rank1251_tensor.mpl.gz) |
| ⟨8,15,35⟩ | **2502** | Q | block simplification | [JSON](../schemes/balanced/8x15x35_m2502_Q.json.gz) · [TXT](../schemes/balanced/8x15x35_2502.txt.gz) · [Maple](maple/balanced/8x15x35_rank2502_tensor.mpl.gz) |
| ⟨8,16,24⟩ | **1842** | Q | block simplification | [JSON](../schemes/balanced/8x16x24_m1842_Q.json.gz) · [TXT](../schemes/balanced/8x16x24_1842.txt.gz) · [Maple](maple/balanced/8x16x24_rank1842_tensor.mpl.gz) |
| ⟨8,16,33⟩ | **2480** | Q | block simplification | [JSON](../schemes/balanced/8x16x33_m2480_Q.json.gz) · [TXT](../schemes/balanced/8x16x33_2480.txt.gz) · [Maple](maple/balanced/8x16x33_rank2480_tensor.mpl.gz) |
| ⟨8,22,22⟩ | **2342** | Q | grouped block reduction | [JSON](../schemes/balanced/8x22x22_m2342_Q.json.gz) · [TXT](../schemes/balanced/8x22x22_2342.txt.gz) · [Maple](maple/balanced/8x22x22_rank2342_tensor.mpl.gz) |
| ⟨8,25,26⟩ | **3083** | Q | grouped block reduction | [JSON](../schemes/balanced/8x25x26_m3083_Q.json.gz) · [TXT](../schemes/balanced/8x25x26_3083.txt.gz) · [Maple](maple/balanced/8x25x26_rank3083_tensor.mpl.gz) |
| ⟨8,25,36⟩ | **4205** | Q | block simplification | [JSON](../schemes/balanced/8x25x36_m4205_Q.json.gz) · [TXT](../schemes/balanced/8x25x36_4205.txt.gz) · [Maple](maple/balanced/8x25x36_rank4205_tensor.mpl.gz) |
| ⟨8,33,33⟩ | **5003** | Q | block simplification | [JSON](../schemes/balanced/8x33x33_m5003_Q.json.gz) · [TXT](../schemes/balanced/8x33x33_5003.txt.gz) · [Maple](maple/balanced/8x33x33_rank5003_tensor.mpl.gz) |
| ⟨9,26,32⟩ | **4292** | Q | block simplification | [JSON](../schemes/balanced/9x26x32_m4292_Q.json.gz) · [TXT](../schemes/balanced/9x26x32_4292.txt.gz) · [Maple](maple/balanced/9x26x32_rank4292_tensor.mpl.gz) |
| ⟨10,11,12⟩ | **838** | Q | grouped block reduction | [JSON](../schemes/balanced/10x11x12_m838_Q.json.gz) · [TXT](../schemes/balanced/10x11x12_838.txt.gz) · [Maple](maple/balanced/10x11x12_rank838_tensor.mpl.gz) |
| ⟨10,11,35⟩ | **2339** | Q | grouped block reduction | [JSON](../schemes/balanced/10x11x35_m2339_Q.json.gz) · [TXT](../schemes/balanced/10x11x35_2339.txt.gz) · [Maple](maple/balanced/10x11x35_rank2339_tensor.mpl.gz) |
| ⟨10,15,33⟩ | **2917** | Z | block simplification | [JSON](../schemes/10x15x33_m2917_Z.json.gz) · [TXT](../schemes/10x15x33_2917.txt.gz) · [Maple](maple/10x15x33_rank2917_tensor.mpl.gz) |
| ⟨10,16,33⟩ | **3124** | Z | block simplification | [JSON](../schemes/10x16x33_m3124_Z.json.gz) · [TXT](../schemes/10x16x33_3124.txt.gz) · [Maple](maple/10x16x33_rank3124_tensor.mpl.gz) |
| ⟨10,16,36⟩ | **3381** | Z | block simplification | [JSON](../schemes/10x16x36_m3381_Z.json.gz) · [TXT](../schemes/10x16x36_3381.txt.gz) · [Maple](maple/10x16x36_rank3381_tensor.mpl.gz) |
| ⟨10,22,36⟩ | **4556** | Q | block simplification | [JSON](../schemes/10x22x36_m4556_Q.json.gz) · [TXT](../schemes/10x22x36_4556.txt.gz) · [Maple](maple/10x22x36_rank4556_tensor.mpl.gz) |
| ⟨11,13,14⟩ | **1263** | Q | grouped block reduction | [JSON](../schemes/balanced/11x13x14_m1263_Q.json.gz) · [TXT](../schemes/balanced/11x13x14_1263.txt.gz) · [Maple](maple/balanced/11x13x14_rank1263_tensor.mpl.gz) |
| ⟨12,13,32⟩ | **2919** | Q | block simplification | [JSON](../schemes/balanced/12x13x32_m2919_Q.json.gz) · [TXT](../schemes/balanced/12x13x32_2919.txt.gz) · [Maple](maple/balanced/12x13x32_rank2919_tensor.mpl.gz) |
| ⟨12,16,26⟩ | **2860** | Q | block simplification | [JSON](../schemes/balanced/12x16x26_m2860_Q.json.gz) · [TXT](../schemes/balanced/12x16x26_2860.txt.gz) · [Maple](maple/balanced/12x16x26_rank2860_tensor.mpl.gz) |
| ⟨13,16,27⟩ | **3244** | Q | block simplification | [JSON](../schemes/balanced/13x16x27_m3244_Q.json.gz) · [TXT](../schemes/balanced/13x16x27_3244.txt.gz) · [Maple](maple/balanced/13x16x27_rank3244_tensor.mpl.gz) |
| ⟨14,22,36⟩ | **6153** | Q | block simplification | [JSON](../schemes/balanced/14x22x36_m6153_Q.json.gz) · [TXT](../schemes/balanced/14x22x36_6153.txt.gz) · [Maple](maple/balanced/14x22x36_rank6153_tensor.mpl.gz) |
| ⟨16,18,24⟩ | **3840** | Q | block simplification | [JSON](../schemes/balanced/16x18x24_m3840_Q.json.gz) · [TXT](../schemes/balanced/16x18x24_3840.txt.gz) · [Maple](maple/balanced/16x18x24_rank3840_tensor.mpl.gz) |
| ⟨16,20,33⟩ | **5925** | Q | block simplification | [JSON](../schemes/balanced/16x20x33_m5925_Q.json.gz) · [TXT](../schemes/balanced/16x20x33_5925.txt.gz) · [Maple](maple/balanced/16x20x33_rank5925_tensor.mpl.gz) |
| ⟨16,26,35⟩ | **7998** | Q | coefficient refinement | [JSON](../schemes/balanced/16x26x35_m7998_Q.json.gz) · [TXT](../schemes/balanced/16x26x35_7998.txt.gz) · [Maple](maple/balanced/16x26x35_rank7998_tensor.mpl.gz) |
| ⟨16,28,36⟩ | **8670** | Q | block simplification | [JSON](../schemes/balanced/16x28x36_m8670_Q.json.gz) · [TXT](../schemes/balanced/16x28x36_8670.txt.gz) · [Maple](maple/balanced/16x28x36_rank8670_tensor.mpl.gz) |
| ⟨16,30,34⟩ | **8856** | Q | block simplification | [JSON](../schemes/balanced/16x30x34_m8856_Q.json.gz) · [TXT](../schemes/balanced/16x30x34_8856.txt.gz) · [Maple](maple/balanced/16x30x34_rank8856_tensor.mpl.gz) |
| ⟨18,22,28⟩ | **6048** | Q | block simplification | [JSON](../schemes/balanced/18x22x28_m6048_Q.json.gz) · [TXT](../schemes/balanced/18x22x28_6048.txt.gz) · [Maple](maple/balanced/18x22x28_rank6048_tensor.mpl.gz) |
| ⟨19,27,33⟩ | **9096** | Q | grouped block reduction | [JSON](../schemes/balanced/19x27x33_m9096_Q.json.gz) · [TXT](../schemes/balanced/19x27x33_9096.txt.gz) · [Maple](maple/balanced/19x27x33_rank9096_tensor.mpl.gz) |
| ⟨21,28,33⟩ | **10431** | Q | grouped block reduction | [JSON](../schemes/balanced/21x28x33_m10431_Q.json.gz) · [TXT](../schemes/balanced/21x28x33_10431.txt.gz) · [Maple](maple/balanced/21x28x33_rank10431_tensor.mpl.gz) |

## Triangles

[Construction notes](../CONSTRUCTION.md)

| Format | Products | Class | Method | Coefficients |
|---|---:|---|---|---|
| ⟨4,4,6⟩ | **72** | Q | triangle | [JSON](../schemes/variants/4x4x6_m72_Q.json.gz) · [TXT](../schemes/variants/4x4x6_72.txt.gz) · [Maple](maple/variants/4x4x6_rank72_tensor.mpl.gz) |

## Interpolation

[Construction notes](../INTERPOLATION.md)

| Format | Products | Class | Method | Coefficients |
|---|---:|---|---|---|
| ⟨3,4,10⟩ | **90** | Q | interpolation | [JSON](../schemes/balanced/3x4x10_m90_Q.json.gz) · [TXT](../schemes/balanced/3x4x10_90.txt.gz) · [Maple](maple/balanced/3x4x10_rank90_tensor.mpl.gz) |
| ⟨3,5,15⟩ | **165** | Q | interpolation | [JSON](../schemes/balanced/3x5x15_m165_Q.json.gz) · [TXT](../schemes/balanced/3x5x15_165.txt.gz) · [Maple](maple/balanced/3x5x15_rank165_tensor.mpl.gz) |
| ⟨3,6,21⟩ | **273** | Q | interpolation | [JSON](../schemes/balanced/3x6x21_m273_Q.json.gz) · [TXT](../schemes/balanced/3x6x21_273.txt.gz) · [Maple](maple/balanced/3x6x21_rank273_tensor.mpl.gz) |
| ⟨3,7,28⟩ | **420** | Q | interpolation | [JSON](../schemes/balanced/3x7x28_m420_Q.json.gz) · [TXT](../schemes/balanced/3x7x28_420.txt.gz) · [Maple](maple/balanced/3x7x28_rank420_tensor.mpl.gz) |
| ⟨6,6,6⟩ | **151** | Q | interpolation | [JSON](../schemes/balanced/6x6x6_m151_Q.json.gz) · [TXT](../schemes/balanced/6x6x6_151.txt.gz) · [Maple](maple/balanced/6x6x6_rank151_tensor.mpl.gz) |
| ⟨6,10,10⟩ | **395** | Q | interpolation | [JSON](../schemes/balanced/6x10x10_m395_Q.json.gz) · [TXT](../schemes/balanced/6x10x10_395.txt.gz) · [Maple](maple/balanced/6x10x10_rank395_tensor.mpl.gz) |
| ⟨6,15,15⟩ | **855** | Q | interpolation | [JSON](../schemes/balanced/6x15x15_m855_Q.json.gz) · [TXT](../schemes/balanced/6x15x15_855.txt.gz) · [Maple](maple/balanced/6x15x15_rank855_tensor.mpl.gz) |
| ⟨10,10,20⟩ | **1220** | Q | interpolation | [JSON](../schemes/balanced/10x10x20_m1220_Q.json.gz) · [TXT](../schemes/balanced/10x10x20_1220.txt.gz) · [Maple](maple/balanced/10x10x20_rank1220_tensor.mpl.gz) |

## Interpolation and aligned blocks

[Construction notes](../construction/interpolation_pairs/README.md)

| Format | Products | Class | Method | Coefficients |
|---|---:|---|---|---|
| ⟨5,6,11⟩ | **235** | Q | aligned block pairs | [JSON](../schemes/balanced/5x6x11_m235_Q.json.gz) · [TXT](../schemes/balanced/5x6x11_235.txt.gz) · [Maple](maple/balanced/5x6x11_rank235_tensor.mpl.gz) |
| ⟨5,7,11⟩ | **276** | Q | aligned block pairs | [JSON](../schemes/balanced/5x7x11_m276_Q.json.gz) · [TXT](../schemes/balanced/5x7x11_276.txt.gz) · [Maple](maple/balanced/5x7x11_rank276_tensor.mpl.gz) |
| ⟨5,7,13⟩ | **322** | Q | aligned block pairs | [JSON](../schemes/balanced/5x7x13_m322_Q.json.gz) · [TXT](../schemes/balanced/5x7x13_322.txt.gz) · [Maple](maple/balanced/5x7x13_rank322_tensor.mpl.gz) |
| ⟨5,7,15⟩ | **374** | Q | aligned block pairs | [JSON](../schemes/balanced/5x7x15_m374_Q.json.gz) · [TXT](../schemes/balanced/5x7x15_374.txt.gz) · [Maple](maple/balanced/5x7x15_rank374_tensor.mpl.gz) |
| ⟨5,8,11⟩ | **310** | Q | aligned block pairs | [JSON](../schemes/balanced/5x8x11_m310_Q.json.gz) · [TXT](../schemes/balanced/5x8x11_310.txt.gz) · [Maple](maple/balanced/5x8x11_rank310_tensor.mpl.gz) |
| ⟨5,8,15⟩ | **416** | Q | aligned block pairs | [JSON](../schemes/balanced/5x8x15_m416_Q.json.gz) · [TXT](../schemes/balanced/5x8x15_416.txt.gz) · [Maple](maple/balanced/5x8x15_rank416_tensor.mpl.gz) |
| ⟨5,8,17⟩ | **468** | Q | aligned block pairs | [JSON](../schemes/balanced/5x8x17_m468_Q.json.gz) · [TXT](../schemes/balanced/5x8x17_468.txt.gz) · [Maple](maple/balanced/5x8x17_rank468_tensor.mpl.gz) |
| ⟨5,9,13⟩ | **410** | ZT | aligned block pairs | [JSON](../schemes/balanced/5x9x13_m410_ZT.json.gz) · [TXT](../schemes/balanced/5x9x13_410.txt.gz) · [Maple](maple/balanced/5x9x13_rank410_tensor.mpl.gz) |
| ⟨6,11,29⟩ | **1185** | Q | sum of reduced blocks | [JSON](../schemes/balanced/6x11x29_m1185_Q.json.gz) · [TXT](../schemes/balanced/6x11x29_1185.txt.gz) · [Maple](maple/balanced/6x11x29_rank1185_tensor.mpl.gz) |
| ⟨7,7,10⟩ | **342** | Q | aligned block pairs | [JSON](../schemes/balanced/7x7x10_m342_Q.json.gz) · [TXT](../schemes/balanced/7x7x10_342.txt.gz) · [Maple](maple/balanced/7x7x10_rank342_tensor.mpl.gz) |
| ⟨7,7,11⟩ | **373** | Q | aligned block pairs | [JSON](../schemes/balanced/7x7x11_m373_Q.json.gz) · [TXT](../schemes/balanced/7x7x11_373.txt.gz) · [Maple](maple/balanced/7x7x11_rank373_tensor.mpl.gz) |
| ⟨7,7,12⟩ | **398** | Q | aligned block pairs | [JSON](../schemes/balanced/7x7x12_m398_Q.json.gz) · [TXT](../schemes/balanced/7x7x12_398.txt.gz) · [Maple](maple/balanced/7x7x12_rank398_tensor.mpl.gz) |
| ⟨7,29,29⟩ | **3619** | Q | aligned block pairs | [JSON](../schemes/balanced/7x29x29_m3619_Q.json.gz) · [TXT](../schemes/balanced/7x29x29_3619.txt.gz) · [Maple](maple/balanced/7x29x29_rank3619_tensor.mpl.gz) |
| ⟨7,29,31⟩ | **3818** | Q | aligned block pairs | [JSON](../schemes/balanced/7x29x31_m3818_Q.json.gz) · [TXT](../schemes/balanced/7x29x31_3818.txt.gz) · [Maple](maple/balanced/7x29x31_rank3818_tensor.mpl.gz) |
| ⟨7,29,32⟩ | **3913** | Z | aligned block pairs | [JSON](../schemes/balanced/7x29x32_m3913_Z.json.gz) · [TXT](../schemes/balanced/7x29x32_3913.txt.gz) · [Maple](maple/balanced/7x29x32_rank3913_tensor.mpl.gz) |
| ⟨8,25,31⟩ | **3633** | Q | aligned block pairs | [JSON](../schemes/balanced/8x25x31_m3633_Q.json.gz) · [TXT](../schemes/balanced/8x25x31_3633.txt.gz) · [Maple](maple/balanced/8x25x31_rank3633_tensor.mpl.gz) |
| ⟨8,27,31⟩ | **3878** | Q | aligned block pairs | [JSON](../schemes/balanced/8x27x31_m3878_Q.json.gz) · [TXT](../schemes/balanced/8x27x31_3878.txt.gz) · [Maple](maple/balanced/8x27x31_rank3878_tensor.mpl.gz) |
| ⟨8,29,29⟩ | **3886** | Q | aligned block pairs | [JSON](../schemes/balanced/8x29x29_m3886_Q.json.gz) · [TXT](../schemes/balanced/8x29x29_3886.txt.gz) · [Maple](maple/balanced/8x29x29_rank3886_tensor.mpl.gz) |
| ⟨10,31,31⟩ | **5544** | Q | aligned block pairs | [JSON](../schemes/balanced/10x31x31_m5544_Q.json.gz) · [TXT](../schemes/balanced/10x31x31_5544.txt.gz) · [Maple](maple/balanced/10x31x31_rank5544_tensor.mpl.gz) |
| ⟨11,11,20⟩ | **1509** | Q | aligned block pairs | [JSON](../schemes/balanced/11x11x20_m1509_Q.json.gz) · [TXT](../schemes/balanced/11x11x20_1509.txt.gz) · [Maple](maple/balanced/11x11x20_rank1509_tensor.mpl.gz) |
| ⟨11,11,21⟩ | **1577** | Q | aligned block pairs | [JSON](../schemes/balanced/11x11x21_m1577_Q.json.gz) · [TXT](../schemes/balanced/11x11x21_1577.txt.gz) · [Maple](maple/balanced/11x11x21_rank1577_tensor.mpl.gz) |
| ⟨11,11,22⟩ | **1645** | Q | aligned block pairs | [JSON](../schemes/balanced/11x11x22_m1645_Q.json.gz) · [TXT](../schemes/balanced/11x11x22_1645.txt.gz) · [Maple](maple/balanced/11x11x22_rank1645_tensor.mpl.gz) |
| ⟨13,13,32⟩ | **3160** | Q | aligned block pairs | [JSON](../schemes/balanced/13x13x32_m3160_Q.json.gz) · [TXT](../schemes/balanced/13x13x32_3160.txt.gz) · [Maple](maple/balanced/13x13x32_rank3160_tensor.mpl.gz) |
| ⟨13,14,22⟩ | **2445** | Q | Strassen with reduced blocks | [JSON](../schemes/balanced/13x14x22_m2445_Q.json.gz) · [TXT](../schemes/balanced/13x14x22_2445.txt.gz) · [Maple](maple/balanced/13x14x22_rank2445_tensor.mpl.gz) |
| ⟨13,14,28⟩ | **3001** | Q | aligned block pairs | [JSON](../schemes/balanced/13x14x28_m3001_Q.json.gz) · [TXT](../schemes/balanced/13x14x28_3001.txt.gz) · [Maple](maple/balanced/13x14x28_rank3001_tensor.mpl.gz) |
| ⟨13,14,31⟩ | **3262** | Q | aligned block pairs | [JSON](../schemes/balanced/13x14x31_m3262_Q.json.gz) · [TXT](../schemes/balanced/13x14x31_3262.txt.gz) · [Maple](maple/balanced/13x14x31_rank3262_tensor.mpl.gz) |
| ⟨13,16,29⟩ | **3549** | Q | aligned block pairs | [JSON](../schemes/balanced/13x16x29_m3549_Q.json.gz) · [TXT](../schemes/balanced/13x16x29_3549.txt.gz) · [Maple](maple/balanced/13x16x29_rank3549_tensor.mpl.gz) |
| ⟨14,14,26⟩ | **3010** | Q | Strassen with reduced blocks | [JSON](../schemes/balanced/14x14x26_m3010_Q.json.gz) · [TXT](../schemes/balanced/14x14x26_3010.txt.gz) · [Maple](maple/balanced/14x14x26_rank3010_tensor.mpl.gz) |
| ⟨14,14,27⟩ | **3103** | Q | Strassen with reduced blocks | [JSON](../schemes/balanced/14x14x27_m3103_Q.json.gz) · [TXT](../schemes/balanced/14x14x27_3103.txt.gz) · [Maple](maple/balanced/14x14x27_rank3103_tensor.mpl.gz) |
| ⟨14,22,22⟩ | **3980** | Q | interpolation pairs | [JSON](../schemes/balanced/14x22x22_m3980_Q.json.gz) · [TXT](../schemes/balanced/14x22x22_3980.txt.gz) · [Maple](maple/balanced/14x22x22_rank3980_tensor.mpl.gz) |
| ⟨14,23,23⟩ | **4304** | Q | interpolation pairs | [JSON](../schemes/balanced/14x23x23_m4304_Q.json.gz) · [TXT](../schemes/balanced/14x23x23_4304.txt.gz) · [Maple](maple/balanced/14x23x23_rank4304_tensor.mpl.gz) |
| ⟨16,22,22⟩ | **4432** | Q | interpolation pairs | [JSON](../schemes/balanced/16x22x22_m4432_Q.json.gz) · [TXT](../schemes/balanced/16x22x22_4432.txt.gz) · [Maple](maple/balanced/16x22x22_rank4432_tensor.mpl.gz) |
| ⟨16,22,23⟩ | **4618** | Q | interpolation pairs | [JSON](../schemes/balanced/16x22x23_m4618_Q.json.gz) · [TXT](../schemes/balanced/16x22x23_4618.txt.gz) · [Maple](maple/balanced/16x22x23_rank4618_tensor.mpl.gz) |
| ⟨16,23,25⟩ | **5144** | Q | aligned block pairs | [JSON](../schemes/balanced/16x23x25_m5144_Q.json.gz) · [TXT](../schemes/balanced/16x23x25_5144.txt.gz) · [Maple](maple/balanced/16x23x25_rank5144_tensor.mpl.gz) |
| ⟨16,29,31⟩ | **7858** | Q | aligned block pairs | [JSON](../schemes/balanced/16x29x31_m7858_Q.json.gz) · [TXT](../schemes/balanced/16x29x31_7858.txt.gz) · [Maple](maple/balanced/16x29x31_rank7858_tensor.mpl.gz) |
| ⟨16,31,31⟩ | **8278** | Q | aligned block pairs | [JSON](../schemes/balanced/16x31x31_m8278_Q.json.gz) · [TXT](../schemes/balanced/16x31x31_8278.txt.gz) · [Maple](maple/balanced/16x31x31_rank8278_tensor.mpl.gz) |
| ⟨17,20,23⟩ | **4434** | Q | aligned block pairs | [JSON](../schemes/balanced/17x20x23_m4434_Q.json.gz) · [TXT](../schemes/balanced/17x20x23_4434.txt.gz) · [Maple](maple/balanced/17x20x23_rank4434_tensor.mpl.gz) |
| ⟨17,22,25⟩ | **5266** | Q | aligned block pairs | [JSON](../schemes/balanced/17x22x25_m5266_Q.json.gz) · [TXT](../schemes/balanced/17x22x25_5266.txt.gz) · [Maple](maple/balanced/17x22x25_rank5266_tensor.mpl.gz) |
| ⟨17,22,28⟩ | **5853** | Q | aligned block pairs | [JSON](../schemes/balanced/17x22x28_m5853_Q.json.gz) · [TXT](../schemes/balanced/17x22x28_5853.txt.gz) · [Maple](maple/balanced/17x22x28_rank5853_tensor.mpl.gz) |
| ⟨17,23,25⟩ | **5465** | Q | aligned block pairs | [JSON](../schemes/balanced/17x23x25_m5465_Q.json.gz) · [TXT](../schemes/balanced/17x23x25_5465.txt.gz) · [Maple](maple/balanced/17x23x25_rank5465_tensor.mpl.gz) |
| ⟨17,23,26⟩ | **5704** | Q | aligned block pairs | [JSON](../schemes/balanced/17x23x26_m5704_Q.json.gz) · [TXT](../schemes/balanced/17x23x26_5704.txt.gz) · [Maple](maple/balanced/17x23x26_rank5704_tensor.mpl.gz) |
| ⟨17,23,27⟩ | **5909** | Q | aligned block pairs | [JSON](../schemes/balanced/17x23x27_m5909_Q.json.gz) · [TXT](../schemes/balanced/17x23x27_5909.txt.gz) · [Maple](maple/balanced/17x23x27_rank5909_tensor.mpl.gz) |
| ⟨17,23,28⟩ | **6098** | Q | aligned block pairs | [JSON](../schemes/balanced/17x23x28_m6098_Q.json.gz) · [TXT](../schemes/balanced/17x23x28_6098.txt.gz) · [Maple](maple/balanced/17x23x28_rank6098_tensor.mpl.gz) |
| ⟨17,23,32⟩ | **6835** | Q | aligned block pairs | [JSON](../schemes/balanced/17x23x32_m6835_Q.json.gz) · [TXT](../schemes/balanced/17x23x32_6835.txt.gz) · [Maple](maple/balanced/17x23x32_rank6835_tensor.mpl.gz) |
| ⟨17,25,26⟩ | **6181** | Q | aligned block pairs | [JSON](../schemes/balanced/17x25x26_m6181_Q.json.gz) · [TXT](../schemes/balanced/17x25x26_6181.txt.gz) · [Maple](maple/balanced/17x25x26_rank6181_tensor.mpl.gz) |
| ⟨17,25,28⟩ | **6615** | Q | aligned block pairs | [JSON](../schemes/balanced/17x25x28_m6615_Q.json.gz) · [TXT](../schemes/balanced/17x25x28_6615.txt.gz) · [Maple](maple/balanced/17x25x28_rank6615_tensor.mpl.gz) |
| ⟨17,26,26⟩ | **6437** | Q | aligned block pairs | [JSON](../schemes/balanced/17x26x26_m6437_Q.json.gz) · [TXT](../schemes/balanced/17x26x26_6437.txt.gz) · [Maple](maple/balanced/17x26x26_rank6437_tensor.mpl.gz) |
| ⟨17,29,29⟩ | **7901** | Q | aligned block pairs | [JSON](../schemes/balanced/17x29x29_m7901_Q.json.gz) · [TXT](../schemes/balanced/17x29x29_7901.txt.gz) · [Maple](maple/balanced/17x29x29_rank7901_tensor.mpl.gz) |
| ⟨17,31,31⟩ | **8807** | Q | aligned block pairs | [JSON](../schemes/balanced/17x31x31_m8807_Q.json.gz) · [TXT](../schemes/balanced/17x31x31_8807.txt.gz) · [Maple](maple/balanced/17x31x31_rank8807_tensor.mpl.gz) |
| ⟨18,23,28⟩ | **6338** | Q | aligned block pairs | [JSON](../schemes/balanced/18x23x28_m6338_Q.json.gz) · [TXT](../schemes/balanced/18x23x28_6338.txt.gz) · [Maple](maple/balanced/18x23x28_rank6338_tensor.mpl.gz) |
| ⟨18,29,29⟩ | **8253** | Q | aligned block pairs | [JSON](../schemes/balanced/18x29x29_m8253_Q.json.gz) · [TXT](../schemes/balanced/18x29x29_8253.txt.gz) · [Maple](maple/balanced/18x29x29_rank8253_tensor.mpl.gz) |
| ⟨18,31,31⟩ | **9241** | Q | aligned block pairs | [JSON](../schemes/balanced/18x31x31_m9241_Q.json.gz) · [TXT](../schemes/balanced/18x31x31_9241.txt.gz) · [Maple](maple/balanced/18x31x31_rank9241_tensor.mpl.gz) |
| ⟨19,31,31⟩ | **9894** | Q | aligned block pairs | [JSON](../schemes/balanced/19x31x31_m9894_Q.json.gz) · [TXT](../schemes/balanced/19x31x31_9894.txt.gz) · [Maple](maple/balanced/19x31x31_rank9894_tensor.mpl.gz) |
| ⟨20,31,31⟩ | **10373** | Q | aligned block pairs | [JSON](../schemes/balanced/20x31x31_m10373_Q.json.gz) · [TXT](../schemes/balanced/20x31x31_10373.txt.gz) · [Maple](maple/balanced/20x31x31_rank10373_tensor.mpl.gz) |
| ⟨23,31,32⟩ | **12028** | Q | aligned block pairs | [JSON](../schemes/balanced/23x31x32_m12028_Q.json.gz) · [TXT](../schemes/balanced/23x31x32_12028.txt.gz) · [Maple](maple/balanced/23x31x32_rank12028_tensor.mpl.gz) |

## Six shared pairs

[Construction notes](../construction/six_pairs/README.md)

| Format | Products | Class | Method | Coefficients |
|---|---:|---|---|---|
| ⟨7,11,12⟩ | **615** | Q | interpolation and VW merging | [JSON](../schemes/balanced/7x11x12_m615_Q.json.gz) · [TXT](../schemes/balanced/7x11x12_615.txt.gz) · [Maple](maple/balanced/7x11x12_rank615_tensor.mpl.gz) · [Original addition plans](../construction/six_pairs/README.md) |

## Cyclic schemes

[Construction notes](../CYCLIC.md)

| Format | Products | Class | Method | Coefficients |
|---|---:|---|---|---|
| ⟨3,5,24⟩ | **264** | ZT | cyclic | [JSON](../schemes/variants/3x5x24_m264_ZT.json.gz) · [TXT](../schemes/variants/3x5x24_264.txt.gz) · [Maple](maple/variants/3x5x24_rank264_tensor.mpl.gz) |
| ⟨3,6,56⟩ | **728** | ZT | cyclic | [JSON](../schemes/balanced/3x6x56_m728_ZT.json.gz) · [TXT](../schemes/balanced/3x6x56_728.txt.gz) · [Maple](maple/balanced/3x6x56_rank728_tensor.mpl.gz) |
| ⟨3,11,24⟩ | **552** | ZT | cyclic | [JSON](../schemes/variants/3x11x24_m552_ZT.json.gz) · [TXT](../schemes/variants/3x11x24_552.txt.gz) · [Maple](maple/variants/3x11x24_rank552_tensor.mpl.gz) |
| ⟨3,15,32⟩ | **992** | ZT | cyclic | [JSON](../schemes/variants/3x15x32_m992_ZT.json.gz) · [TXT](../schemes/variants/3x15x32_992.txt.gz) · [Maple](maple/variants/3x15x32_rank992_tensor.mpl.gz) |
| ⟨4,5,60⟩ | **840** | ZT | cyclic | [JSON](../schemes/balanced/4x5x60_m840_ZT.json.gz) · [TXT](../schemes/balanced/4x5x60_840.txt.gz) · [Maple](maple/balanced/4x5x60_rank840_tensor.mpl.gz) |
| ⟨4,6,70⟩ | **1155** | ZT | cyclic | [JSON](../schemes/balanced/4x6x70_m1155_ZT.json.gz) · [TXT](../schemes/balanced/4x6x70_1155.txt.gz) · [Maple](maple/balanced/4x6x70_rank1155_tensor.mpl.gz) |
| ⟨4,7,80⟩ | **1520** | ZT | cyclic | [JSON](../schemes/balanced/4x7x80_m1520_ZT.json.gz) · [TXT](../schemes/balanced/4x7x80_1520.txt.gz) · [Maple](maple/balanced/4x7x80_rank1520_tensor.mpl.gz) |
| ⟨4,9,20⟩ | **480** | ZT | cyclic | [JSON](../schemes/variants/4x9x20_m480_ZT.json.gz) · [TXT](../schemes/variants/4x9x20_480.txt.gz) · [Maple](maple/variants/4x9x20_rank480_tensor.mpl.gz) |
| ⟨4,14,30⟩ | **1095** | ZT | cyclic | [JSON](../schemes/variants/4x14x30_m1095_ZT.json.gz) · [TXT](../schemes/variants/4x14x30_1095.txt.gz) · [Maple](maple/variants/4x14x30_rank1095_tensor.mpl.gz) |
| ⟨5,6,84⟩ | **1680** | ZT | cyclic | [JSON](../schemes/balanced/5x6x84_m1680_ZT.json.gz) · [TXT](../schemes/balanced/5x6x84_1680.txt.gz) · [Maple](maple/balanced/5x6x84_rank1680_tensor.mpl.gz) |
| ⟨5,7,48⟩ | **1104** | ZT | cyclic | [JSON](../schemes/balanced/5x7x48_m1104_ZT.json.gz) · [TXT](../schemes/balanced/5x7x48_1104.txt.gz) · [Maple](maple/balanced/5x7x48_rank1104_tensor.mpl.gz) |
| ⟨6,6,14⟩ | **329** | ZT | cyclic | [JSON](../schemes/variants/6x6x14_m329_ZT.json.gz) · [TXT](../schemes/variants/6x6x14_329.txt.gz) · [Maple](maple/variants/6x6x14_rank329_tensor.mpl.gz) |
| ⟨6,7,112⟩ | **3024** | ZT | cyclic | [JSON](../schemes/balanced/6x7x112_m3024_ZT.json.gz) · [TXT](../schemes/balanced/6x7x112_3024.txt.gz) · [Maple](maple/balanced/6x7x112_rank3024_tensor.mpl.gz) |
| ⟨6,13,28⟩ | **1344** | ZT | cyclic | [JSON](../schemes/variants/6x13x28_m1344_ZT.json.gz) · [TXT](../schemes/variants/6x13x28_1344.txt.gz) · [Maple](maple/variants/6x13x28_rank1344_tensor.mpl.gz) |
| ⟨7,15,32⟩ | **2016** | ZT | cyclic | [JSON](../schemes/variants/7x15x32_m2016_ZT.json.gz) · [TXT](../schemes/variants/7x15x32_2016.txt.gz) · [Maple](maple/variants/7x15x32_rank2016_tensor.mpl.gz) |
| ⟨8,8,18⟩ | **711** | ZT | cyclic | [JSON](../schemes/variants/8x8x18_m711_ZT.json.gz) · [TXT](../schemes/variants/8x8x18_711.txt.gz) · [Maple](maple/variants/8x8x18_rank711_tensor.mpl.gz) |
| ⟨9,9,20⟩ | **980** | ZT | cyclic | [JSON](../schemes/variants/9x9x20_m980_ZT.json.gz) · [TXT](../schemes/variants/9x9x20_980.txt.gz) · [Maple](maple/variants/9x9x20_rank980_tensor.mpl.gz) |
| ⟨10,10,22⟩ | **1309** | ZT | cyclic | [JSON](../schemes/variants/10x10x22_m1309_ZT.json.gz) · [TXT](../schemes/variants/10x10x22_1309.txt.gz) · [Maple](maple/variants/10x10x22_rank1309_tensor.mpl.gz) |
| ⟨11,11,24⟩ | **1704** | ZT | cyclic | [JSON](../schemes/variants/11x11x24_m1704_ZT.json.gz) · [TXT](../schemes/variants/11x11x24_1704.txt.gz) · [Maple](maple/variants/11x11x24_rank1704_tensor.mpl.gz) |
| ⟨13,13,28⟩ | **2716** | ZT | cyclic | [JSON](../schemes/variants/13x13x28_m2716_ZT.json.gz) · [TXT](../schemes/variants/13x13x28_2716.txt.gz) · [Maple](maple/variants/13x13x28_rank2716_tensor.mpl.gz) |
| ⟨14,14,30⟩ | **3345** | ZT | cyclic | [JSON](../schemes/variants/14x14x30_m3345_ZT.json.gz) · [TXT](../schemes/variants/14x14x30_3345.txt.gz) · [Maple](maple/variants/14x14x30_rank3345_tensor.mpl.gz) |

## Two periods and paired cuts

[Construction notes](../construction/two_periods/README.md)

| Format | Products | Class | Method | Coefficients |
|---|---:|---|---|---|
| ⟨3,9,18⟩ | **358** | ZT | two periods | [JSON](../schemes/balanced/3x9x18_m358_ZT.json.gz) · [TXT](../schemes/balanced/3x9x18_358.txt.gz) · [Maple](maple/balanced/3x9x18_rank358_tensor.mpl.gz) |
| ⟨3,9,19⟩ | **377** | ZT | two-period cut | [JSON](../schemes/balanced/3x9x19_m377_ZT.json.gz) · [TXT](../schemes/balanced/3x9x19_377.txt.gz) · [Maple](maple/balanced/3x9x19_rank377_tensor.mpl.gz) |
| ⟨3,10,21⟩ | **459** | ZT | two-period cut | [JSON](../schemes/balanced/3x10x21_m459_ZT.json.gz) · [TXT](../schemes/balanced/3x10x21_459.txt.gz) · [Maple](maple/balanced/3x10x21_rank459_tensor.mpl.gz) |
| ⟨3,12,25⟩ | **636** | ZT | two periods | [JSON](../schemes/balanced/3x12x25_m636_ZT.json.gz) · [TXT](../schemes/balanced/3x12x25_636.txt.gz) · [Maple](maple/balanced/3x12x25_rank636_tensor.mpl.gz) |
| ⟨3,12,29⟩ | **744** | ZT | two-period sum | [JSON](../schemes/balanced/3x12x29_m744_ZT.json.gz) · [TXT](../schemes/balanced/3x12x29_744.txt.gz) · [Maple](maple/balanced/3x12x29_rank744_tensor.mpl.gz) |
| ⟨3,12,31⟩ | **796** | Q | two-period sum | [JSON](../schemes/balanced/3x12x31_m796_Q.json.gz) · [TXT](../schemes/balanced/3x12x31_796.txt.gz) · [Maple](maple/balanced/3x12x31_rank796_tensor.mpl.gz) |
| ⟨3,13,26⟩ | **726** | ZT | two periods | [JSON](../schemes/balanced/3x13x26_m726_ZT.json.gz) · [TXT](../schemes/balanced/3x13x26_726.txt.gz) · [Maple](maple/balanced/3x13x26_rank726_tensor.mpl.gz) |
| ⟨3,13,27⟩ | **753** | ZT | two-period cut | [JSON](../schemes/balanced/3x13x27_m753_ZT.json.gz) · [TXT](../schemes/balanced/3x13x27_753.txt.gz) · [Maple](maple/balanced/3x13x27_rank753_tensor.mpl.gz) |
| ⟨3,14,29⟩ | **867** | ZT | two-period cut | [JSON](../schemes/balanced/3x14x29_m867_ZT.json.gz) · [TXT](../schemes/balanced/3x14x29_867.txt.gz) · [Maple](maple/balanced/3x14x29_rank867_tensor.mpl.gz) |
| ⟨3,16,32⟩ | **1086** | ZT | two-period cut | [JSON](../schemes/balanced/3x16x32_m1086_ZT.json.gz) · [TXT](../schemes/balanced/3x16x32_1086.txt.gz) · [Maple](maple/balanced/3x16x32_rank1086_tensor.mpl.gz) |
| ⟨3,17,19⟩ | **701** | Q | two-period sum | [JSON](../schemes/balanced/3x17x19_m701_Q.json.gz) · [TXT](../schemes/balanced/3x17x19_701.txt.gz) · [Maple](maple/balanced/3x17x19_rank701_tensor.mpl.gz) |
| ⟨3,18,21⟩ | **815** | Q | two-period sum | [JSON](../schemes/balanced/3x18x21_m815_Q.json.gz) · [TXT](../schemes/balanced/3x18x21_815.txt.gz) · [Maple](maple/balanced/3x18x21_rank815_tensor.mpl.gz) |
| ⟨3,18,25⟩ | **963** | Q | two-period sum | [JSON](../schemes/balanced/3x18x25_m963_Q.json.gz) · [TXT](../schemes/balanced/3x18x25_963.txt.gz) · [Maple](maple/balanced/3x18x25_rank963_tensor.mpl.gz) |
| ⟨3,20,25⟩ | **1062** | Q | two-period sum | [JSON](../schemes/balanced/3x20x25_m1062_Q.json.gz) · [TXT](../schemes/balanced/3x20x25_1062.txt.gz) · [Maple](maple/balanced/3x20x25_rank1062_tensor.mpl.gz) |
| ⟨3,23,25⟩ | **1221** | ZT | two-period sum | [JSON](../schemes/balanced/3x23x25_m1221_ZT.json.gz) · [TXT](../schemes/balanced/3x23x25_1221.txt.gz) · [Maple](maple/balanced/3x23x25_rank1221_tensor.mpl.gz) |
| ⟨3,27,32⟩ | **1816** | Q | two-period sum | [JSON](../schemes/balanced/3x27x32_m1816_Q.json.gz) · [TXT](../schemes/balanced/3x27x32_1816.txt.gz) · [Maple](maple/balanced/3x27x32_rank1816_tensor.mpl.gz) |
| ⟨3,31,32⟩ | **2078** | ZT | two-period sum | [JSON](../schemes/balanced/3x31x32_m2078_ZT.json.gz) · [TXT](../schemes/balanced/3x31x32_2078.txt.gz) · [Maple](maple/balanced/3x31x32_rank2078_tensor.mpl.gz) |
| ⟨4,6,27⟩ | **463** | ZT | two-period cut | [JSON](../schemes/balanced/4x6x27_m463_ZT.json.gz) · [TXT](../schemes/balanced/4x6x27_463.txt.gz) · [Maple](maple/balanced/4x6x27_rank463_tensor.mpl.gz) |
| ⟨4,6,29⟩ | **486** | ZT | two periods | [JSON](../schemes/balanced/4x6x29_m486_ZT.json.gz) · [TXT](../schemes/balanced/4x6x29_486.txt.gz) · [Maple](maple/balanced/4x6x29_rank486_tensor.mpl.gz) |
| ⟨4,6,31⟩ | **525** | ZT | two-period sum | [JSON](../schemes/balanced/4x6x31_m525_ZT.json.gz) · [TXT](../schemes/balanced/4x6x31_525.txt.gz) · [Maple](maple/balanced/4x6x31_rank525_tensor.mpl.gz) |
| ⟨4,6,33⟩ | **558** | Q | two-period sum | [JSON](../schemes/balanced/4x6x33_m558_Q.json.gz) · [TXT](../schemes/balanced/4x6x33_558.txt.gz) · [Maple](maple/balanced/4x6x33_rank558_tensor.mpl.gz) |
| ⟨4,7,37⟩ | **721** | ZT | two-period sum | [JSON](../schemes/balanced/4x7x37_m721_ZT.json.gz) · [TXT](../schemes/balanced/4x7x37_721.txt.gz) · [Maple](maple/balanced/4x7x37_rank721_tensor.mpl.gz) |
| ⟨4,7,38⟩ | **742** | ZT | two-period sum | [JSON](../schemes/balanced/4x7x38_m742_ZT.json.gz) · [TXT](../schemes/balanced/4x7x38_742.txt.gz) · [Maple](maple/balanced/4x7x38_rank742_tensor.mpl.gz) |
| ⟨4,7,39⟩ | **759** | ZT | two-period sum | [JSON](../schemes/balanced/4x7x39_m759_ZT.json.gz) · [TXT](../schemes/balanced/4x7x39_759.txt.gz) · [Maple](maple/balanced/4x7x39_rank759_tensor.mpl.gz) |
| ⟨4,7,40⟩ | **782** | Q | two-period sum | [JSON](../schemes/balanced/4x7x40_m782_Q.json.gz) · [TXT](../schemes/balanced/4x7x40_782.txt.gz) · [Maple](maple/balanced/4x7x40_rank782_tensor.mpl.gz) |
| ⟨4,7,41⟩ | **801** | Q | two-period sum | [JSON](../schemes/balanced/4x7x41_m801_Q.json.gz) · [TXT](../schemes/balanced/4x7x41_801.txt.gz) · [Maple](maple/balanced/4x7x41_rank801_tensor.mpl.gz) |
| ⟨4,7,42⟩ | **822** | Q | two-period sum | [JSON](../schemes/balanced/4x7x42_m822_Q.json.gz) · [TXT](../schemes/balanced/4x7x42_822.txt.gz) · [Maple](maple/balanced/4x7x42_rank822_tensor.mpl.gz) |
| ⟨4,7,43⟩ | **840** | ZT | two-period sum | [JSON](../schemes/balanced/4x7x43_m840_ZT.json.gz) · [TXT](../schemes/balanced/4x7x43_840.txt.gz) · [Maple](maple/balanced/4x7x43_rank840_tensor.mpl.gz) |
| ⟨4,7,44⟩ | **863** | ZT | two-period cut | [JSON](../schemes/balanced/4x7x44_m863_ZT.json.gz) · [TXT](../schemes/balanced/4x7x44_863.txt.gz) · [Maple](maple/balanced/4x7x44_rank863_tensor.mpl.gz) |
| ⟨4,7,45⟩ | **881** | ZT | two-period cut | [JSON](../schemes/balanced/4x7x45_m881_ZT.json.gz) · [TXT](../schemes/balanced/4x7x45_881.txt.gz) · [Maple](maple/balanced/4x7x45_rank881_tensor.mpl.gz) |
| ⟨5,7,73⟩ | **1720** | ZT | two-period sum | [JSON](../schemes/balanced/5x7x73_m1720_ZT.json.gz) · [TXT](../schemes/balanced/5x7x73_1720.txt.gz) · [Maple](maple/balanced/5x7x73_rank1720_tensor.mpl.gz) |

## The 80-product grid

[Construction notes](../GRID.md)

| Format | Products | Class | Method | Coefficients |
|---|---:|---|---|---|
| ⟨3,4,9⟩ | **80** | Q | 3×4×9 grid | [JSON](../schemes/balanced/3x4x9_m80_Q.json.gz) · [TXT](../schemes/balanced/3x4x9_80.txt.gz) · [Maple](maple/balanced/3x4x9_rank80_tensor.mpl.gz) |
| ⟨3,4,11⟩ | **100** | Q | 3×4×9 grid | [JSON](../schemes/balanced/3x4x11_m100_Q.json.gz) · [TXT](../schemes/balanced/3x4x11_100.txt.gz) · [Maple](maple/balanced/3x4x11_rank100_tensor.mpl.gz) |
| ⟨3,4,15⟩ | **134** | Q | 3×4×9 grid | [JSON](../schemes/balanced/3x4x15_m134_Q.json.gz) · [TXT](../schemes/balanced/3x4x15_134.txt.gz) · [Maple](maple/balanced/3x4x15_rank134_tensor.mpl.gz) |
| ⟨3,4,16⟩ | **143** | Q | 3×4×9 grid | [JSON](../schemes/balanced/3x4x16_m143_Q.json.gz) · [TXT](../schemes/balanced/3x4x16_143.txt.gz) · [Maple](maple/balanced/3x4x16_rank143_tensor.mpl.gz) |
| ⟨3,4,19⟩ | **170** | Q | 3×4×9 grid | [JSON](../schemes/balanced/3x4x19_m170_Q.json.gz) · [TXT](../schemes/balanced/3x4x19_170.txt.gz) · [Maple](maple/balanced/3x4x19_rank170_tensor.mpl.gz) |
| ⟨3,4,21⟩ | **188** | Q | 3×4×9 grid | [JSON](../schemes/balanced/3x4x21_m188_Q.json.gz) · [TXT](../schemes/balanced/3x4x21_188.txt.gz) · [Maple](maple/balanced/3x4x21_rank188_tensor.mpl.gz) |
| ⟨3,4,22⟩ | **197** | Q | 3×4×9 grid | [JSON](../schemes/balanced/3x4x22_m197_Q.json.gz) · [TXT](../schemes/balanced/3x4x22_197.txt.gz) · [Maple](maple/balanced/3x4x22_rank197_tensor.mpl.gz) |
| ⟨3,4,23⟩ | **206** | Q | 3×4×9 grid | [JSON](../schemes/balanced/3x4x23_m206_Q.json.gz) · [TXT](../schemes/balanced/3x4x23_206.txt.gz) · [Maple](maple/balanced/3x4x23_rank206_tensor.mpl.gz) |
| ⟨3,8,9⟩ | **160** | Q | 3×4×9 grid | [JSON](../schemes/balanced/3x8x9_m160_Q.json.gz) · [TXT](../schemes/balanced/3x8x9_160.txt.gz) · [Maple](maple/balanced/3x8x9_rank160_tensor.mpl.gz) |
| ⟨3,9,9⟩ | **182** | Q | 3×4×9 grid | [JSON](../schemes/balanced/3x9x9_m182_Q.json.gz) · [TXT](../schemes/balanced/3x9x9_182.txt.gz) · [Maple](maple/balanced/3x9x9_rank182_tensor.mpl.gz) |
| ⟨3,9,11⟩ | **221** | Q | 3×4×9 grid | [JSON](../schemes/balanced/3x9x11_m221_Q.json.gz) · [TXT](../schemes/balanced/3x9x11_221.txt.gz) · [Maple](maple/balanced/3x9x11_rank221_tensor.mpl.gz) |
| ⟨3,9,15⟩ | **299** | Q | 3×4×9 grid | [JSON](../schemes/balanced/3x9x15_m299_Q.json.gz) · [TXT](../schemes/balanced/3x9x15_299.txt.gz) · [Maple](maple/balanced/3x9x15_rank299_tensor.mpl.gz) |
| ⟨3,11,16⟩ | **383** | Q | 3×4×9 grid | [JSON](../schemes/balanced/3x11x16_m383_Q.json.gz) · [TXT](../schemes/balanced/3x11x16_383.txt.gz) · [Maple](maple/balanced/3x11x16_rank383_tensor.mpl.gz) |
| ⟨3,15,28⟩ | **900** | Q | 3×4×9 grid | [JSON](../schemes/balanced/3x15x28_m900_Q.json.gz) · [TXT](../schemes/balanced/3x15x28_900.txt.gz) · [Maple](maple/balanced/3x15x28_rank900_tensor.mpl.gz) |
| ⟨3,16,18⟩ | **623** | Q | 3×4×9 grid | [JSON](../schemes/balanced/3x16x18_m623_Q.json.gz) · [TXT](../schemes/balanced/3x16x18_623.txt.gz) · [Maple](maple/balanced/3x16x18_rank623_tensor.mpl.gz) |
| ⟨3,18,28⟩ | **1072** | Q | 3×4×9 grid | [JSON](../schemes/balanced/3x18x28_m1072_Q.json.gz) · [TXT](../schemes/balanced/3x18x28_1072.txt.gz) · [Maple](maple/balanced/3x18x28_rank1072_tensor.mpl.gz) |
| ⟨3,22,28⟩ | **1301** | Q | 3×4×9 grid | [JSON](../schemes/balanced/3x22x28_m1301_Q.json.gz) · [TXT](../schemes/balanced/3x22x28_1301.txt.gz) · [Maple](maple/balanced/3x22x28_rank1301_tensor.mpl.gz) |
| ⟨4,7,9⟩ | **184** | Q | 3×4×9 grid | [JSON](../schemes/balanced/4x7x9_m184_Q.json.gz) · [TXT](../schemes/balanced/4x7x9_184.txt.gz) · [Maple](maple/balanced/4x7x9_rank184_tensor.mpl.gz) |
| ⟨4,21,27⟩ | **1437** | Q | 3×4×9 grid | [JSON](../schemes/balanced/4x21x27_m1437_Q.json.gz) · [TXT](../schemes/balanced/4x21x27_1437.txt.gz) · [Maple](maple/balanced/4x21x27_rank1437_tensor.mpl.gz) |
| ⟨9,24,27⟩ | **3200** | Q | 3×4×9 grid | [JSON](../schemes/balanced/9x24x27_m3200_Q.json.gz) · [TXT](../schemes/balanced/9x24x27_3200.txt.gz) · [Maple](maple/balanced/9x24x27_rank3200_tensor.mpl.gz) |
| ⟨9,24,29⟩ | **3520** | Q | 3×4×9 grid | [JSON](../schemes/balanced/9x24x29_m3520_Q.json.gz) · [TXT](../schemes/balanced/9x24x29_3520.txt.gz) · [Maple](maple/balanced/9x24x29_rank3520_tensor.mpl.gz) |
| ⟨9,26,27⟩ | **3560** | Q | 3×4×9 grid | [JSON](../schemes/balanced/9x26x27_m3560_Q.json.gz) · [TXT](../schemes/balanced/9x26x27_3560.txt.gz) · [Maple](maple/balanced/9x26x27_rank3560_tensor.mpl.gz) |
| ⟨12,18,27⟩ | **3200** | Q | 3×4×9 grid | [JSON](../schemes/balanced/12x18x27_m3200_Q.json.gz) · [TXT](../schemes/balanced/12x18x27_3200.txt.gz) · [Maple](maple/balanced/12x18x27_rank3200_tensor.mpl.gz) |
| ⟨12,18,29⟩ | **3515** | Q | 3×4×9 grid | [JSON](../schemes/balanced/12x18x29_m3515_Q.json.gz) · [TXT](../schemes/balanced/12x18x29_3515.txt.gz) · [Maple](maple/balanced/12x18x29_rank3515_tensor.mpl.gz) |
| ⟨12,20,27⟩ | **3668** | Q | 3×4×9 grid | [JSON](../schemes/balanced/12x20x27_m3668_Q.json.gz) · [TXT](../schemes/balanced/12x20x27_3668.txt.gz) · [Maple](maple/balanced/12x20x27_rank3668_tensor.mpl.gz) |
| ⟨14,18,27⟩ | **3884** | Q | 3×4×9 grid | [JSON](../schemes/balanced/14x18x27_m3884_Q.json.gz) · [TXT](../schemes/balanced/14x18x27_3884.txt.gz) · [Maple](maple/balanced/14x18x27_rank3884_tensor.mpl.gz) |

## Pair elimination

[Construction notes](../construction/pair_reductions/README.md#pair-elimination)

| Format | Products | Class | Method | Coefficients |
|---|---:|---|---|---|
| ⟨3,13,31⟩ | **867** | Q | flip and pair elimination | [JSON](../schemes/balanced/3x13x31_m867_Q.json.gz) · [TXT](../schemes/balanced/3x13x31_867.txt.gz) · [Maple](maple/balanced/3x13x31_rank867_tensor.mpl.gz) |
| ⟨3,17,20⟩ | **730** | Q | flip and pair elimination | [JSON](../schemes/balanced/3x17x20_m730_Q.json.gz) · [TXT](../schemes/balanced/3x17x20_730.txt.gz) · [Maple](maple/balanced/3x17x20_rank730_tensor.mpl.gz) |
| ⟨5,28,29⟩ | **2592** | Q | pair elimination | [JSON](../schemes/balanced/5x28x29_m2592_Q.json.gz) · [TXT](../schemes/balanced/5x28x29_2592.txt.gz) · [Maple](maple/balanced/5x28x29_rank2592_tensor.mpl.gz) |
| ⟨6,19,22⟩ | **1558** | Q | pair elimination | [JSON](../schemes/balanced/6x19x22_m1558_Q.json.gz) · [TXT](../schemes/balanced/6x19x22_1558.txt.gz) · [Maple](maple/balanced/6x19x22_rank1558_tensor.mpl.gz) |
| ⟨6,22,23⟩ | **1846** | Q | flip and pair elimination | [JSON](../schemes/balanced/6x22x23_m1846_Q.json.gz) · [TXT](../schemes/balanced/6x22x23_1846.txt.gz) · [Maple](maple/balanced/6x22x23_rank1846_tensor.mpl.gz) |
| ⟨7,11,19⟩ | **953** | Q | pair elimination | [JSON](../schemes/balanced/7x11x19_m953_Q.json.gz) · [TXT](../schemes/balanced/7x11x19_953.txt.gz) · [Maple](maple/balanced/7x11x19_rank953_tensor.mpl.gz) |
| ⟨7,26,27⟩ | **3026** | Q | flip and pair elimination | [JSON](../schemes/balanced/7x26x27_m3026_Q.json.gz) · [TXT](../schemes/balanced/7x26x27_3026.txt.gz) · [Maple](maple/balanced/7x26x27_rank3026_tensor.mpl.gz) |
| ⟨9,15,23⟩ | **1837** | Q | pair elimination | [JSON](../schemes/balanced/9x15x23_m1837_Q.json.gz) · [TXT](../schemes/balanced/9x15x23_1837.txt.gz) · [Maple](maple/balanced/9x15x23_rank1837_tensor.mpl.gz) |
| ⟨9,23,26⟩ | **3086** | Q | pair elimination | [JSON](../schemes/balanced/9x23x26_m3086_Q.json.gz) · [TXT](../schemes/balanced/9x23x26_3086.txt.gz) · [Maple](maple/balanced/9x23x26_rank3086_tensor.mpl.gz) |
| ⟨9,23,27⟩ | **3147** | Q | pair elimination | [JSON](../schemes/balanced/9x23x27_m3147_Q.json.gz) · [TXT](../schemes/balanced/9x23x27_3147.txt.gz) · [Maple](maple/balanced/9x23x27_rank3147_tensor.mpl.gz) |
| ⟨9,25,26⟩ | **3319** | Q | pair elimination | [JSON](../schemes/balanced/9x25x26_m3319_Q.json.gz) · [TXT](../schemes/balanced/9x25x26_3319.txt.gz) · [Maple](maple/balanced/9x25x26_rank3319_tensor.mpl.gz) |
| ⟨9,26,29⟩ | **3882** | Q | pair elimination | [JSON](../schemes/balanced/9x26x29_m3882_Q.json.gz) · [TXT](../schemes/balanced/9x26x29_3882.txt.gz) · [Maple](maple/balanced/9x26x29_rank3882_tensor.mpl.gz) |
| ⟨9,35,35⟩ | **6193** | Q | pair elimination | [JSON](../schemes/balanced/9x35x35_m6193_Q.json.gz) · [TXT](../schemes/balanced/9x35x35_6193.txt.gz) · [Maple](maple/balanced/9x35x35_rank6193_tensor.mpl.gz) |
| ⟨11,16,35⟩ | **3619** | Q | pair elimination | [JSON](../schemes/balanced/11x16x35_m3619_Q.json.gz) · [TXT](../schemes/balanced/11x16x35_3619.txt.gz) · [Maple](maple/balanced/11x16x35_rank3619_tensor.mpl.gz) |
| ⟨11,16,36⟩ | **3680** | Q | pair elimination | [JSON](../schemes/balanced/11x16x36_m3680_Q.json.gz) · [TXT](../schemes/balanced/11x16x36_3680.txt.gz) · [Maple](maple/balanced/11x16x36_rank3680_tensor.mpl.gz) |
| ⟨12,17,26⟩ | **3074** | Q | pair elimination | [JSON](../schemes/balanced/12x17x26_m3074_Q.json.gz) · [TXT](../schemes/balanced/12x17x26_3074.txt.gz) · [Maple](maple/balanced/12x17x26_rank3074_tensor.mpl.gz) |
| ⟨12,17,27⟩ | **3137** | Q | pair elimination | [JSON](../schemes/balanced/12x17x27_m3137_Q.json.gz) · [TXT](../schemes/balanced/12x17x27_3137.txt.gz) · [Maple](maple/balanced/12x17x27_rank3137_tensor.mpl.gz) |
| ⟨12,19,26⟩ | **3356** | Q | pair elimination | [JSON](../schemes/balanced/12x19x26_m3356_Q.json.gz) · [TXT](../schemes/balanced/12x19x26_3356.txt.gz) · [Maple](maple/balanced/12x19x26_rank3356_tensor.mpl.gz) |
| ⟨12,32,35⟩ | **7320** | Q | pair elimination | [JSON](../schemes/balanced/12x32x35_m7320_Q.json.gz) · [TXT](../schemes/balanced/12x32x35_7320.txt.gz) · [Maple](maple/balanced/12x32x35_rank7320_tensor.mpl.gz) |
| ⟨12,35,35⟩ | **8041** | Q | pair elimination | [JSON](../schemes/balanced/12x35x35_m8041_Q.json.gz) · [TXT](../schemes/balanced/12x35x35_8041.txt.gz) · [Maple](maple/balanced/12x35x35_rank8041_tensor.mpl.gz) |
| ⟨14,16,24⟩ | **3131** | Q | pair elimination | [JSON](../schemes/balanced/14x16x24_m3131_Q.json.gz) · [TXT](../schemes/balanced/14x16x24_3131.txt.gz) · [Maple](maple/balanced/14x16x24_rank3131_tensor.mpl.gz) |
| ⟨15,27,28⟩ | **6201** | Q | pair elimination | [JSON](../schemes/balanced/15x27x28_m6201_Q.json.gz) · [TXT](../schemes/balanced/15x27x28_6201.txt.gz) · [Maple](maple/balanced/15x27x28_rank6201_tensor.mpl.gz) |
| ⟨16,29,35⟩ | **8866** | Q | pair elimination | [JSON](../schemes/balanced/16x29x35_m8866_Q.json.gz) · [TXT](../schemes/balanced/16x29x35_8866.txt.gz) · [Maple](maple/balanced/16x29x35_rank8866_tensor.mpl.gz) |
| ⟨20,28,32⟩ | **9604** | Q | pair elimination | [JSON](../schemes/balanced/20x28x32_m9604_Q.json.gz) · [TXT](../schemes/balanced/20x28x32_9604.txt.gz) · [Maple](maple/balanced/20x28x32_rank9604_tensor.mpl.gz) |
| ⟨22,23,28⟩ | **7259** | Q | pair substitution | [JSON](../schemes/balanced/22x23x28_m7259_Q.json.gz) · [TXT](../schemes/balanced/22x23x28_7259.txt.gz) · [Maple](maple/balanced/22x23x28_rank7259_tensor.mpl.gz) |
| ⟨22,23,29⟩ | **7546** | Q | pair substitution | [JSON](../schemes/balanced/22x23x29_m7546_Q.json.gz) · [TXT](../schemes/balanced/22x23x29_7546.txt.gz) · [Maple](maple/balanced/22x23x29_rank7546_tensor.mpl.gz) |
| ⟨22,28,29⟩ | **9483** | Q | pair substitution | [JSON](../schemes/balanced/22x28x29_m9483_Q.json.gz) · [TXT](../schemes/balanced/22x28x29_9483.txt.gz) · [Maple](maple/balanced/22x28x29_rank9483_tensor.mpl.gz) |
| ⟨22,28,32⟩ | **10451** | Q | pair substitution | [JSON](../schemes/balanced/22x28x32_m10451_Q.json.gz) · [TXT](../schemes/balanced/22x28x32_10451.txt.gz) · [Maple](maple/balanced/22x28x32_rank10451_tensor.mpl.gz) |
| ⟨22,29,29⟩ | **9838** | Q | pair substitution | [JSON](../schemes/balanced/22x29x29_m9838_Q.json.gz) · [TXT](../schemes/balanced/22x29x29_9838.txt.gz) · [Maple](maple/balanced/22x29x29_rank9838_tensor.mpl.gz) |
| ⟨22,29,32⟩ | **10853** | Q | pair substitution | [JSON](../schemes/balanced/22x29x32_m10853_Q.json.gz) · [TXT](../schemes/balanced/22x29x32_10853.txt.gz) · [Maple](maple/balanced/22x29x32_rank10853_tensor.mpl.gz) |

## Projections and elimination

[Construction notes](../construction/coordinates/README.md#projections-and-elimination)

| Format | Products | Class | Method | Coefficients |
|---|---:|---|---|---|
| ⟨3,7,15⟩ | **231** | ZT | projection and elimination | [JSON](../schemes/reduced/3x7x15_m231_ZT.json.gz) · [TXT](../schemes/reduced/3x7x15_231.txt.gz) · [Maple](maple/reduced/3x7x15_rank231_tensor.mpl.gz) |
| ⟨3,7,16⟩ | **240** | ZT | projection and elimination | [JSON](../schemes/balanced/3x7x16_m240_ZT.json.gz) · [TXT](../schemes/balanced/3x7x16_240.txt.gz) · [Maple](maple/balanced/3x7x16_rank240_tensor.mpl.gz) |
| ⟨3,8,16⟩ | **285** | ZT | projection and elimination | [JSON](../schemes/balanced/3x8x16_m285_ZT.json.gz) · [TXT](../schemes/balanced/3x8x16_285.txt.gz) · [Maple](maple/balanced/3x8x16_rank285_tensor.mpl.gz) |
| ⟨3,11,23⟩ | **539** | ZT | projection and elimination | [JSON](../schemes/balanced/3x11x23_m539_ZT.json.gz) · [TXT](../schemes/balanced/3x11x23_539.txt.gz) · [Maple](maple/balanced/3x11x23_rank539_tensor.mpl.gz) |
| ⟨3,15,30⟩ | **956** | ZT | projection and elimination | [JSON](../schemes/balanced/3x15x30_m956_ZT.json.gz) · [TXT](../schemes/balanced/3x15x30_956.txt.gz) · [Maple](maple/balanced/3x15x30_rank956_tensor.mpl.gz) |
| ⟨3,15,31⟩ | **975** | ZT | projection and elimination | [JSON](../schemes/balanced/3x15x31_m975_ZT.json.gz) · [TXT](../schemes/balanced/3x15x31_975.txt.gz) · [Maple](maple/balanced/3x15x31_rank975_tensor.mpl.gz) |
| ⟨4,9,19⟩ | **468** | ZT | projection and elimination | [JSON](../schemes/balanced/4x9x19_m468_ZT.json.gz) · [TXT](../schemes/balanced/4x9x19_468.txt.gz) · [Maple](maple/balanced/4x9x19_rank468_tensor.mpl.gz) |
| ⟨5,7,14⟩ | **346** | ZT | projection and elimination | [JSON](../schemes/balanced/5x7x14_m346_ZT.json.gz) · [TXT](../schemes/balanced/5x7x14_346.txt.gz) · [Maple](maple/balanced/5x7x14_rank346_tensor.mpl.gz) |
| ⟨5,11,22⟩ | **806** | ZT | projection and elimination | [JSON](../schemes/balanced/5x11x22_m806_ZT.json.gz) · [TXT](../schemes/balanced/5x11x22_806.txt.gz) · [Maple](maple/balanced/5x11x22_rank806_tensor.mpl.gz) |
| ⟨5,11,23⟩ | **825** | ZT | projection and elimination | [JSON](../schemes/balanced/5x11x23_m825_ZT.json.gz) · [TXT](../schemes/balanced/5x11x23_825.txt.gz) · [Maple](maple/balanced/5x11x23_rank825_tensor.mpl.gz) |
| ⟨5,11,24⟩ | **840** | ZT | projection and elimination | [JSON](../schemes/balanced/5x11x24_m840_ZT.json.gz) · [TXT](../schemes/balanced/5x11x24_840.txt.gz) · [Maple](maple/balanced/5x11x24_rank840_tensor.mpl.gz) |
| ⟨5,12,25⟩ | **972** | ZT | projection and elimination | [JSON](../schemes/balanced/5x12x25_m972_ZT.json.gz) · [TXT](../schemes/balanced/5x12x25_972.txt.gz) · [Maple](maple/balanced/5x12x25_rank972_tensor.mpl.gz) |
| ⟨6,7,15⟩ | **420** | ZT | projection and elimination | [JSON](../schemes/balanced/6x7x15_m420_ZT.json.gz) · [TXT](../schemes/balanced/6x7x15_420.txt.gz) · [Maple](maple/balanced/6x7x15_rank420_tensor.mpl.gz) |
| ⟨7,7,15⟩ | **483** | ZT | projection and elimination | [JSON](../schemes/reduced/7x7x15_m483_ZT.json.gz) · [TXT](../schemes/reduced/7x7x15_483.txt.gz) · [Maple](maple/reduced/7x7x15_rank483_tensor.mpl.gz) |
| ⟨7,7,16⟩ | **496** | ZT | projection and elimination | [JSON](../schemes/balanced/7x7x16_m496_ZT.json.gz) · [TXT](../schemes/balanced/7x7x16_496.txt.gz) · [Maple](maple/balanced/7x7x16_rank496_tensor.mpl.gz) |
| ⟨7,15,31⟩ | **1995** | ZT | projection and elimination | [JSON](../schemes/balanced/7x15x31_m1995_ZT.json.gz) · [TXT](../schemes/balanced/7x15x31_1995.txt.gz) · [Maple](maple/balanced/7x15x31_rank1995_tensor.mpl.gz) |
| ⟨8,8,17⟩ | **696** | ZT | projection and elimination | [JSON](../schemes/balanced/8x8x17_m696_ZT.json.gz) · [TXT](../schemes/balanced/8x8x17_696.txt.gz) · [Maple](maple/balanced/8x8x17_rank696_tensor.mpl.gz) |
| ⟨9,9,19⟩ | **963** | ZT | projection and elimination | [JSON](../schemes/balanced/9x9x19_m963_ZT.json.gz) · [TXT](../schemes/balanced/9x9x19_963.txt.gz) · [Maple](maple/balanced/9x9x19_rank963_tensor.mpl.gz) |
| ⟨10,10,21⟩ | **1290** | ZT | projection and elimination | [JSON](../schemes/balanced/10x10x21_m1290_ZT.json.gz) · [TXT](../schemes/balanced/10x10x21_1290.txt.gz) · [Maple](maple/balanced/10x10x21_rank1290_tensor.mpl.gz) |
| ⟨13,13,27⟩ | **2691** | ZT | projection and elimination | [JSON](../schemes/balanced/13x13x27_m2691_ZT.json.gz) · [TXT](../schemes/balanced/13x13x27_2691.txt.gz) · [Maple](maple/balanced/13x13x27_rank2691_tensor.mpl.gz) |

## Sums and corner blocks

[Construction notes](../construction/coordinates/README.md#sums-and-corner-blocks)

| Format | Products | Class | Method | Coefficients |
|---|---:|---|---|---|
| ⟨3,15,16⟩ | **525** | ZT | sums of projections | [JSON](../schemes/balanced/3x15x16_m525_ZT.json.gz) · [TXT](../schemes/balanced/3x15x16_525.txt.gz) · [Maple](maple/balanced/3x15x16_rank525_tensor.mpl.gz) |
| ⟨3,17,21⟩ | **771** | Q | sums of projections | [JSON](../schemes/balanced/3x17x21_m771_Q.json.gz) · [TXT](../schemes/balanced/3x17x21_771.txt.gz) · [Maple](maple/balanced/3x17x21_rank771_tensor.mpl.gz) |
| ⟨3,17,22⟩ | **808** | Q | sums of projections | [JSON](../schemes/balanced/3x17x22_m808_Q.json.gz) · [TXT](../schemes/balanced/3x17x22_808.txt.gz) · [Maple](maple/balanced/3x17x22_rank808_tensor.mpl.gz) |
| ⟨3,17,23⟩ | **842** | Q | sums of projections | [JSON](../schemes/balanced/3x17x23_m842_Q.json.gz) · [TXT](../schemes/balanced/3x17x23_842.txt.gz) · [Maple](maple/balanced/3x17x23_rank842_tensor.mpl.gz) |
| ⟨3,18,22⟩ | **854** | Q | sums of projections | [JSON](../schemes/balanced/3x18x22_m854_Q.json.gz) · [TXT](../schemes/balanced/3x18x22_854.txt.gz) · [Maple](maple/balanced/3x18x22_rank854_tensor.mpl.gz) |
| ⟨3,18,31⟩ | **1184** | Q | sums of projections | [JSON](../schemes/balanced/3x18x31_m1184_Q.json.gz) · [TXT](../schemes/balanced/3x18x31_1184.txt.gz) · [Maple](maple/balanced/3x18x31_rank1184_tensor.mpl.gz) |
| ⟨3,19,23⟩ | **929** | Q | sums of projections | [JSON](../schemes/balanced/3x19x23_m929_Q.json.gz) · [TXT](../schemes/balanced/3x19x23_929.txt.gz) · [Maple](maple/balanced/3x19x23_rank929_tensor.mpl.gz) |
| ⟨3,22,23⟩ | **1078** | ZT | sums of projections | [JSON](../schemes/balanced/3x22x23_m1078_ZT.json.gz) · [TXT](../schemes/balanced/3x22x23_1078.txt.gz) · [Maple](maple/balanced/3x22x23_rank1078_tensor.mpl.gz) |
| ⟨3,23,27⟩ | **1319** | Q | sums of projections | [JSON](../schemes/balanced/3x23x27_m1319_Q.json.gz) · [TXT](../schemes/balanced/3x23x27_1319.txt.gz) · [Maple](maple/balanced/3x23x27_rank1319_tensor.mpl.gz) |
| ⟨3,23,31⟩ | **1508** | Q | sums of projections | [JSON](../schemes/balanced/3x23x31_m1508_Q.json.gz) · [TXT](../schemes/balanced/3x23x31_1508.txt.gz) · [Maple](maple/balanced/3x23x31_rank1508_tensor.mpl.gz) |
| ⟨3,29,31⟩ | **1887** | ZT | sums of projections | [JSON](../schemes/balanced/3x29x31_m1887_ZT.json.gz) · [TXT](../schemes/balanced/3x29x31_1887.txt.gz) · [Maple](maple/balanced/3x29x31_rank1887_tensor.mpl.gz) |
| ⟨3,30,31⟩ | **1950** | ZT | sums of projections | [JSON](../schemes/balanced/3x30x31_m1950_ZT.json.gz) · [TXT](../schemes/balanced/3x30x31_1950.txt.gz) · [Maple](maple/balanced/3x30x31_rank1950_tensor.mpl.gz) |
| ⟨7,30,31⟩ | **3943** | Q | corner Strassen | [JSON](../schemes/balanced/7x30x31_m3943_Q.json.gz) · [TXT](../schemes/balanced/7x30x31_3943.txt.gz) · [Maple](maple/balanced/7x30x31_rank3943_tensor.mpl.gz) |
| ⟨9,19,22⟩ | **2194** | Q | sums of projections | [JSON](../schemes/balanced/9x19x22_m2194_Q.json.gz) · [TXT](../schemes/balanced/9x19x22_2194.txt.gz) · [Maple](maple/balanced/9x19x22_rank2194_tensor.mpl.gz) |
| ⟨9,19,28⟩ | **2790** | Q | sums of projections | [JSON](../schemes/balanced/9x19x28_m2790_Q.json.gz) · [TXT](../schemes/balanced/9x19x28_2790.txt.gz) · [Maple](maple/balanced/9x19x28_rank2790_tensor.mpl.gz) |
| ⟨19,22,29⟩ | **6644** | Q | sums of projections | [JSON](../schemes/balanced/19x22x29_m6644_Q.json.gz) · [TXT](../schemes/balanced/19x22x29_6644.txt.gz) · [Maple](maple/balanced/19x22x29_rank6644_tensor.mpl.gz) |
| ⟨19,22,32⟩ | **7335** | Q | sums of projections | [JSON](../schemes/balanced/19x22x32_m7335_Q.json.gz) · [TXT](../schemes/balanced/19x22x32_7335.txt.gz) · [Maple](maple/balanced/19x22x32_rank7335_tensor.mpl.gz) |

## Grouped 2x3x4 products

[Construction notes](../construction/grouped_234/README.md)

| Format | Products | Class | Method | Coefficients |
|---|---:|---|---|---|
| ⟨11,32,35⟩ | **7008** | Q | grouped 2×3×4 | [JSON](../schemes/balanced/11x32x35_m7008_Q.json.gz) · [TXT](../schemes/balanced/11x32x35_7008.txt.gz) · [Maple](maple/balanced/11x32x35_rank7008_tensor.mpl.gz) |
| ⟨11,32,36⟩ | **7118** | Q | grouped 2×3×4 | [JSON](../schemes/balanced/11x32x36_m7118_Q.json.gz) · [TXT](../schemes/balanced/11x32x36_7118.txt.gz) · [Maple](maple/balanced/11x32x36_rank7118_tensor.mpl.gz) |

## Grouped grid blocks

[Construction notes](../construction/pair_reductions/README.md#grouped-grids)

| Format | Products | Class | Method | Coefficients |
|---|---:|---|---|---|
| ⟨5,16,19⟩ | **1011** | Q | grouped grid blocks | [JSON](../schemes/balanced/5x16x19_m1011_Q.json.gz) · [TXT](../schemes/balanced/5x16x19_1011.txt.gz) · [Maple](maple/balanced/5x16x19_rank1011_tensor.mpl.gz) |
| ⟨5,18,21⟩ | **1230** | Q | grouped grid blocks | [JSON](../schemes/balanced/5x18x21_m1230_Q.json.gz) · [TXT](../schemes/balanced/5x18x21_1230.txt.gz) · [Maple](maple/balanced/5x18x21_rank1230_tensor.mpl.gz) |
| ⟨5,18,30⟩ | **1706** | Q | grouped grid blocks | [JSON](../schemes/balanced/5x18x30_m1706_Q.json.gz) · [TXT](../schemes/balanced/5x18x30_1706.txt.gz) · [Maple](maple/balanced/5x18x30_rank1706_tensor.mpl.gz) |
| ⟨5,21,24⟩ | **1609** | Q | grouped grid blocks | [JSON](../schemes/balanced/5x21x24_m1609_Q.json.gz) · [TXT](../schemes/balanced/5x21x24_1609.txt.gz) · [Maple](maple/balanced/5x21x24_rank1609_tensor.mpl.gz) |
| ⟨5,24,24⟩ | **1814** | Q | grouped grid blocks | [JSON](../schemes/balanced/5x24x24_m1814_Q.json.gz) · [TXT](../schemes/balanced/5x24x24_1814.txt.gz) · [Maple](maple/balanced/5x24x24_rank1814_tensor.mpl.gz) |
| ⟨5,24,30⟩ | **2267** | Q | grouped grid blocks | [JSON](../schemes/balanced/5x24x30_m2267_Q.json.gz) · [TXT](../schemes/balanced/5x24x30_2267.txt.gz) · [Maple](maple/balanced/5x24x30_rank2267_tensor.mpl.gz) |
| ⟨5,28,32⟩ | **2826** | Q | grouped grid blocks | [JSON](../schemes/balanced/5x28x32_m2826_Q.json.gz) · [TXT](../schemes/balanced/5x28x32_2826.txt.gz) · [Maple](maple/balanced/5x28x32_rank2826_tensor.mpl.gz) |
| ⟨5,30,30⟩ | **2837** | Q | grouped grid blocks | [JSON](../schemes/balanced/5x30x30_m2837_Q.json.gz) · [TXT](../schemes/balanced/5x30x30_2837.txt.gz) · [Maple](maple/balanced/5x30x30_rank2837_tensor.mpl.gz) |
| ⟨6,8,36⟩ | **1116** | Q | grouped grid blocks | [JSON](../schemes/balanced/6x8x36_m1116_Q.json.gz) · [TXT](../schemes/balanced/6x8x36_1116.txt.gz) · [Maple](maple/balanced/6x8x36_rank1116_tensor.mpl.gz) |
| ⟨6,20,34⟩ | **2469** | Q | grouped grid blocks | [JSON](../schemes/balanced/6x20x34_m2469_Q.json.gz) · [TXT](../schemes/balanced/6x20x34_2469.txt.gz) · [Maple](maple/balanced/6x20x34_rank2469_tensor.mpl.gz) |
| ⟨6,20,35⟩ | **2512** | Q | grouped grid blocks | [JSON](../schemes/balanced/6x20x35_m2512_Q.json.gz) · [TXT](../schemes/balanced/6x20x35_2512.txt.gz) · [Maple](maple/balanced/6x20x35_rank2512_tensor.mpl.gz) |
| ⟨7,12,17⟩ | **930** | Q | grouped grid blocks | [JSON](../schemes/7x12x17_m930_Q.json.gz) · [TXT](../schemes/7x12x17_930.txt.gz) · [Maple](maple/7x12x17_rank930_tensor.mpl.gz) |
| ⟨7,16,17⟩ | **1230** | Q | grouped grid blocks | [JSON](../schemes/balanced/7x16x17_m1230_Q.json.gz) · [TXT](../schemes/balanced/7x16x17_1230.txt.gz) · [Maple](maple/balanced/7x16x17_rank1230_tensor.mpl.gz) |
| ⟨8,9,35⟩ | **1568** | Q | grouped grid blocks | [JSON](../schemes/balanced/8x9x35_m1568_Q.json.gz) · [TXT](../schemes/balanced/8x9x35_1568.txt.gz) · [Maple](maple/balanced/8x9x35_rank1568_tensor.mpl.gz) |
| ⟨8,9,36⟩ | **1598** | Q | grouped grid blocks | [JSON](../schemes/balanced/8x9x36_m1598_Q.json.gz) · [TXT](../schemes/balanced/8x9x36_1598.txt.gz) · [Maple](maple/balanced/8x9x36_rank1598_tensor.mpl.gz) |
| ⟨9,13,16⟩ | **1143** | Q | grouped grid blocks | [JSON](../schemes/balanced/9x13x16_m1143_Q.json.gz) · [TXT](../schemes/balanced/9x13x16_1143.txt.gz) · [Maple](maple/balanced/9x13x16_rank1143_tensor.mpl.gz) |
| ⟨9,24,35⟩ | **4230** | Q | grouped grid blocks | [JSON](../schemes/balanced/9x24x35_m4230_Q.json.gz) · [TXT](../schemes/balanced/9x24x35_4230.txt.gz) · [Maple](maple/balanced/9x24x35_rank4230_tensor.mpl.gz) |
| ⟨9,24,36⟩ | **4314** | Q | grouped grid blocks | [JSON](../schemes/balanced/9x24x36_m4314_Q.json.gz) · [TXT](../schemes/balanced/9x24x36_4314.txt.gz) · [Maple](maple/balanced/9x24x36_rank4314_tensor.mpl.gz) |
| ⟨9,28,34⟩ | **4865** | Q | grouped grid blocks | [JSON](../schemes/balanced/9x28x34_m4865_Q.json.gz) · [TXT](../schemes/balanced/9x28x34_4865.txt.gz) · [Maple](maple/balanced/9x28x34_rank4865_tensor.mpl.gz) |
| ⟨9,28,35⟩ | **4950** | Q | grouped grid blocks | [JSON](../schemes/balanced/9x28x35_m4950_Q.json.gz) · [TXT](../schemes/balanced/9x28x35_4950.txt.gz) · [Maple](maple/balanced/9x28x35_rank4950_tensor.mpl.gz) |
| ⟨9,28,36⟩ | **5034** | Q | grouped grid blocks | [JSON](../schemes/balanced/9x28x36_m5034_Q.json.gz) · [TXT](../schemes/balanced/9x28x36_5034.txt.gz) · [Maple](maple/balanced/9x28x36_rank5034_tensor.mpl.gz) |
| ⟨9,32,34⟩ | **5560** | Q | grouped grid blocks | [JSON](../schemes/balanced/9x32x34_m5560_Q.json.gz) · [TXT](../schemes/balanced/9x32x34_5560.txt.gz) · [Maple](maple/balanced/9x32x34_rank5560_tensor.mpl.gz) |
| ⟨9,32,35⟩ | **5650** | Q | grouped grid blocks | [JSON](../schemes/balanced/9x32x35_m5650_Q.json.gz) · [TXT](../schemes/balanced/9x32x35_5650.txt.gz) · [Maple](maple/balanced/9x32x35_rank5650_tensor.mpl.gz) |
| ⟨9,32,36⟩ | **5752** | Q | grouped grid blocks | [JSON](../schemes/balanced/9x32x36_m5752_Q.json.gz) · [TXT](../schemes/balanced/9x32x36_5752.txt.gz) · [Maple](maple/balanced/9x32x36_rank5752_tensor.mpl.gz) |
| ⟨9,35,36⟩ | **6295** | Q | grouped grid blocks | [JSON](../schemes/balanced/9x35x36_m6295_Q.json.gz) · [TXT](../schemes/balanced/9x35x36_6295.txt.gz) · [Maple](maple/balanced/9x35x36_rank6295_tensor.mpl.gz) |
| ⟨9,36,36⟩ | **6398** | Q | grouped grid blocks | [JSON](../schemes/balanced/9x36x36_m6398_Q.json.gz) · [TXT](../schemes/balanced/9x36x36_6398.txt.gz) · [Maple](maple/balanced/9x36x36_rank6398_tensor.mpl.gz) |
| ⟨10,13,16⟩ | **1294** | Q | grouping and elimination | [JSON](../schemes/balanced/10x13x16_m1294_Q.json.gz) · [TXT](../schemes/balanced/10x13x16_1294.txt.gz) · [Maple](maple/balanced/10x13x16_rank1294_tensor.mpl.gz) |
| ⟨12,16,34⟩ | **3704** | Q | grouped grid blocks | [JSON](../schemes/balanced/12x16x34_m3704_Q.json.gz) · [TXT](../schemes/balanced/12x16x34_3704.txt.gz) · [Maple](maple/balanced/12x16x34_rank3704_tensor.mpl.gz) |
| ⟨12,16,35⟩ | **3777** | Q | grouped grid blocks | [JSON](../schemes/balanced/12x16x35_m3777_Q.json.gz) · [TXT](../schemes/balanced/12x16x35_3777.txt.gz) · [Maple](maple/balanced/12x16x35_rank3777_tensor.mpl.gz) |
| ⟨12,16,36⟩ | **3837** | Q | grouped grid blocks | [JSON](../schemes/balanced/12x16x36_m3837_Q.json.gz) · [TXT](../schemes/balanced/12x16x36_3837.txt.gz) · [Maple](maple/balanced/12x16x36_rank3837_tensor.mpl.gz) |
| ⟨12,35,36⟩ | **8170** | Q | grouped grid blocks | [JSON](../schemes/balanced/12x35x36_m8170_Q.json.gz) · [TXT](../schemes/balanced/12x35x36_8170.txt.gz) · [Maple](maple/balanced/12x35x36_rank8170_tensor.mpl.gz) |
| ⟨12,36,36⟩ | **8314** | Q | grouped grid blocks | [JSON](../schemes/balanced/12x36x36_m8314_Q.json.gz) · [TXT](../schemes/balanced/12x36x36_8314.txt.gz) · [Maple](maple/balanced/12x36x36_rank8314_tensor.mpl.gz) |
| ⟨13,13,16⟩ | **1669** | Q | grouped grid blocks | [JSON](../schemes/balanced/13x13x16_m1669_Q.json.gz) · [TXT](../schemes/balanced/13x13x16_1669.txt.gz) · [Maple](maple/balanced/13x13x16_rank1669_tensor.mpl.gz) |
| ⟨13,16,17⟩ | **2135** | Q | grouped grid blocks | [JSON](../schemes/balanced/13x16x17_m2135_Q.json.gz) · [TXT](../schemes/balanced/13x16x17_2135.txt.gz) · [Maple](maple/balanced/13x16x17_rank2135_tensor.mpl.gz) |
| ⟨13,16,18⟩ | **2214** | Q | grouped grid blocks | [JSON](../schemes/balanced/13x16x18_m2214_Q.json.gz) · [TXT](../schemes/balanced/13x16x18_2214.txt.gz) · [Maple](maple/balanced/13x16x18_rank2214_tensor.mpl.gz) |
| ⟨13,16,19⟩ | **2373** | Q | grouped grid blocks | [JSON](../schemes/balanced/13x16x19_m2373_Q.json.gz) · [TXT](../schemes/balanced/13x16x19_2373.txt.gz) · [Maple](maple/balanced/13x16x19_rank2373_tensor.mpl.gz) |
| ⟨16,16,30⟩ | **4310** | Q | grouped grid blocks | [JSON](../schemes/balanced/16x16x30_m4310_Q.json.gz) · [TXT](../schemes/balanced/16x16x30_4310.txt.gz) · [Maple](maple/balanced/16x16x30_rank4310_tensor.mpl.gz) |
| ⟨16,20,24⟩ | **4306** | Q | grouped grid blocks | [JSON](../schemes/balanced/16x20x24_m4306_Q.json.gz) · [TXT](../schemes/balanced/16x20x24_4306.txt.gz) · [Maple](maple/balanced/16x20x24_rank4306_tensor.mpl.gz) |
| ⟨16,25,30⟩ | **6546** | Q | grouping and elimination | [JSON](../schemes/balanced/16x25x30_m6546_Q.json.gz) · [TXT](../schemes/balanced/16x25x30_6546.txt.gz) · [Maple](maple/balanced/16x25x30_rank6546_tensor.mpl.gz) |
| ⟨16,27,34⟩ | **8039** | Q | grouped grid blocks | [JSON](../schemes/balanced/16x27x34_m8039_Q.json.gz) · [TXT](../schemes/balanced/16x27x34_8039.txt.gz) · [Maple](maple/balanced/16x27x34_rank8039_tensor.mpl.gz) |
| ⟨16,27,35⟩ | **8172** | Q | grouped grid blocks | [JSON](../schemes/balanced/16x27x35_m8172_Q.json.gz) · [TXT](../schemes/balanced/16x27x35_8172.txt.gz) · [Maple](maple/balanced/16x27x35_rank8172_tensor.mpl.gz) |
| ⟨16,27,36⟩ | **8316** | Q | grouped grid blocks | [JSON](../schemes/balanced/16x27x36_m8316_Q.json.gz) · [TXT](../schemes/balanced/16x27x36_8316.txt.gz) · [Maple](maple/balanced/16x27x36_rank8316_tensor.mpl.gz) |
| ⟨16,30,32⟩ | **8220** | Q | grouped grid blocks | [JSON](../schemes/balanced/16x30x32_m8220_Q.json.gz) · [TXT](../schemes/balanced/16x30x32_8220.txt.gz) · [Maple](maple/balanced/16x30x32_rank8220_tensor.mpl.gz) |
| ⟨16,30,35⟩ | **9038** | Q | grouped grid blocks | [JSON](../schemes/balanced/16x30x35_m9038_Q.json.gz) · [TXT](../schemes/balanced/16x30x35_9038.txt.gz) · [Maple](maple/balanced/16x30x35_rank9038_tensor.mpl.gz) |
| ⟨16,30,36⟩ | **9185** | Q | grouped grid blocks | [JSON](../schemes/balanced/16x30x36_m9185_Q.json.gz) · [TXT](../schemes/balanced/16x30x36_9185.txt.gz) · [Maple](maple/balanced/16x30x36_rank9185_tensor.mpl.gz) |
| ⟨18,24,28⟩ | **6528** | Q | grouped grid blocks | [JSON](../schemes/balanced/18x24x28_m6528_Q.json.gz) · [TXT](../schemes/balanced/18x24x28_6528.txt.gz) · [Maple](maple/balanced/18x24x28_rank6528_tensor.mpl.gz) |
| ⟨18,25,32⟩ | **7665** | Q | grouped grid blocks | [JSON](../schemes/balanced/18x25x32_m7665_Q.json.gz) · [TXT](../schemes/balanced/18x25x32_7665.txt.gz) · [Maple](maple/balanced/18x25x32_rank7665_tensor.mpl.gz) |
| ⟨18,26,32⟩ | **8001** | Q | grouped grid blocks | [JSON](../schemes/balanced/18x26x32_m8001_Q.json.gz) · [TXT](../schemes/balanced/18x26x32_8001.txt.gz) · [Maple](maple/balanced/18x26x32_rank8001_tensor.mpl.gz) |
| ⟨19,25,32⟩ | **8249** | Q | grouping and elimination | [JSON](../schemes/balanced/19x25x32_m8249_Q.json.gz) · [TXT](../schemes/balanced/19x25x32_8249.txt.gz) · [Maple](maple/balanced/19x25x32_rank8249_tensor.mpl.gz) |
| ⟨19,29,32⟩ | **9602** | Q | grouped grid blocks | [JSON](../schemes/balanced/19x29x32_m9602_Q.json.gz) · [TXT](../schemes/balanced/19x29x32_9602.txt.gz) · [Maple](maple/balanced/19x29x32_rank9602_tensor.mpl.gz) |
| ⟨20,32,32⟩ | **10860** | Q | grouped grid blocks | [JSON](../schemes/balanced/20x32x32_m10860_Q.json.gz) · [TXT](../schemes/balanced/20x32x32_10860.txt.gz) · [Maple](maple/balanced/20x32x32_rank10860_tensor.mpl.gz) |

## Practical grid blocks

[Construction notes](../construction/grid_variants/README.md#lower-product-counts)

| Format | Products | Class | Method | Coefficients |
|---|---:|---|---|---|
| ⟨9,24,25⟩ | **3064** | Q | practical grid blocks | [JSON](../schemes/balanced/9x24x25_m3064_Q.json.gz) · [TXT](../schemes/balanced/9x24x25_3064.txt.gz) · [Maple](maple/balanced/9x24x25_rank3064_tensor.mpl.gz) |
| ⟨9,24,26⟩ | **3138** | Q | practical grid blocks | [JSON](../schemes/balanced/9x24x26_m3138_Q.json.gz) · [TXT](../schemes/balanced/9x24x26_3138.txt.gz) · [Maple](maple/balanced/9x24x26_rank3138_tensor.mpl.gz) |
| ⟨9,26,26⟩ | **3485** | Q | practical grid sum | [JSON](../schemes/balanced/9x26x26_m3485_Q.json.gz) · [TXT](../schemes/balanced/9x26x26_3485.txt.gz) · [Maple](maple/balanced/9x26x26_rank3485_tensor.mpl.gz) |
| ⟨12,18,26⟩ | **3138** | Q | practical grid blocks | [JSON](../schemes/balanced/12x18x26_m3138_Q.json.gz) · [TXT](../schemes/balanced/12x18x26_3138.txt.gz) · [Maple](maple/balanced/12x18x26_rank3138_tensor.mpl.gz) |
| ⟨16,18,26⟩ | **4224** | Q | practical grid blocks | [JSON](../schemes/balanced/16x18x26_m4224_Q.json.gz) · [TXT](../schemes/balanced/16x18x26_4224.txt.gz) · [Maple](maple/balanced/16x18x26_rank4224_tensor.mpl.gz) |
| ⟨16,18,27⟩ | **4314** | Q | practical grid blocks | [JSON](../schemes/balanced/16x18x27_m4314_Q.json.gz) · [TXT](../schemes/balanced/16x18x27_4314.txt.gz) · [Maple](maple/balanced/16x18x27_rank4314_tensor.mpl.gz) |
| ⟨16,21,27⟩ | **5034** | Q | practical grid blocks | [JSON](../schemes/balanced/16x21x27_m5034_Q.json.gz) · [TXT](../schemes/balanced/16x21x27_5034.txt.gz) · [Maple](maple/balanced/16x21x27_rank5034_tensor.mpl.gz) |
| ⟨16,27,27⟩ | **6398** | Q | practical grid blocks | [JSON](../schemes/balanced/16x27x27_m6398_Q.json.gz) · [TXT](../schemes/balanced/16x27x27_6398.txt.gz) · [Maple](maple/balanced/16x27x27_rank6398_tensor.mpl.gz) |

## XOR grid and sums

[Construction notes](../construction/grid_variants/README.md#equal-product-counts)

| Format | Products | Class | Method | Coefficients |
|---|---:|---|---|---|
| ⟨3,8,20⟩ | **336** | Q | XOR grid | [JSON](../schemes/balanced/3x8x20_m336_Q.json.gz) · [TXT](../schemes/balanced/3x8x20_336.txt.gz) · [Maple](maple/balanced/3x8x20_rank336_tensor.mpl.gz) |
| ⟨3,8,24⟩ | **408** | Q | XOR grid sum | [JSON](../schemes/balanced/3x8x24_m408_Q.json.gz) · [TXT](../schemes/balanced/3x8x24_408.txt.gz) · [Maple](maple/balanced/3x8x24_rank408_tensor.mpl.gz) |
| ⟨3,8,25⟩ | **426** | Q | XOR grid sum | [JSON](../schemes/balanced/3x8x25_m426_Q.json.gz) · [TXT](../schemes/balanced/3x8x25_426.txt.gz) · [Maple](maple/balanced/3x8x25_rank426_tensor.mpl.gz) |
| ⟨3,8,29⟩ | **496** | Q | XOR grid sum | [JSON](../schemes/balanced/3x8x29_m496_Q.json.gz) · [TXT](../schemes/balanced/3x8x29_496.txt.gz) · [Maple](maple/balanced/3x8x29_rank496_tensor.mpl.gz) |
| ⟨3,10,20⟩ | **436** | Q | XOR grid sum | [JSON](../schemes/balanced/3x10x20_m436_Q.json.gz) · [TXT](../schemes/balanced/3x10x20_436.txt.gz) · [Maple](maple/balanced/3x10x20_rank436_tensor.mpl.gz) |
| ⟨3,11,20⟩ | **471** | Q | XOR grid sum | [JSON](../schemes/balanced/3x11x20_m471_Q.json.gz) · [TXT](../schemes/balanced/3x11x20_471.txt.gz) · [Maple](maple/balanced/3x11x20_rank471_tensor.mpl.gz) |
| ⟨3,12,20⟩ | **516** | Q | XOR grid sum | [JSON](../schemes/balanced/3x12x20_m516_Q.json.gz) · [TXT](../schemes/balanced/3x12x20_516.txt.gz) · [Maple](maple/balanced/3x12x20_rank516_tensor.mpl.gz) |
| ⟨3,15,20⟩ | **639** | Q | XOR grid sum | [JSON](../schemes/balanced/3x15x20_m639_Q.json.gz) · [TXT](../schemes/balanced/3x15x20_639.txt.gz) · [Maple](maple/balanced/3x15x20_rank639_tensor.mpl.gz) |
| ⟨3,16,20⟩ | **672** | Q | XOR grid sum | [JSON](../schemes/balanced/3x16x20_m672_Q.json.gz) · [TXT](../schemes/balanced/3x16x20_672.txt.gz) · [Maple](maple/balanced/3x16x20_rank672_tensor.mpl.gz) |
| ⟨3,18,20⟩ | **772** | Q | XOR grid sum | [JSON](../schemes/balanced/3x18x20_m772_Q.json.gz) · [TXT](../schemes/balanced/3x18x20_772.txt.gz) · [Maple](maple/balanced/3x18x20_rank772_tensor.mpl.gz) |
| ⟨3,19,20⟩ | **807** | Q | XOR grid sum | [JSON](../schemes/balanced/3x19x20_m807_Q.json.gz) · [TXT](../schemes/balanced/3x19x20_807.txt.gz) · [Maple](maple/balanced/3x19x20_rank807_tensor.mpl.gz) |
| ⟨3,20,20⟩ | **852** | Q | XOR grid sum | [JSON](../schemes/balanced/3x20x20_m852_Q.json.gz) · [TXT](../schemes/balanced/3x20x20_852.txt.gz) · [Maple](maple/balanced/3x20x20_rank852_tensor.mpl.gz) |
| ⟨3,20,23⟩ | **975** | Q | XOR grid sum | [JSON](../schemes/balanced/3x20x23_m975_Q.json.gz) · [TXT](../schemes/balanced/3x20x23_975.txt.gz) · [Maple](maple/balanced/3x20x23_rank975_tensor.mpl.gz) |
| ⟨3,20,24⟩ | **1008** | Q | XOR grid sum | [JSON](../schemes/balanced/3x20x24_m1008_Q.json.gz) · [TXT](../schemes/balanced/3x20x24_1008.txt.gz) · [Maple](maple/balanced/3x20x24_rank1008_tensor.mpl.gz) |
| ⟨3,20,26⟩ | **1108** | Q | XOR grid sum | [JSON](../schemes/balanced/3x20x26_m1108_Q.json.gz) · [TXT](../schemes/balanced/3x20x26_1108.txt.gz) · [Maple](maple/balanced/3x20x26_rank1108_tensor.mpl.gz) |
| ⟨3,20,27⟩ | **1143** | Q | XOR grid sum | [JSON](../schemes/balanced/3x20x27_m1143_Q.json.gz) · [TXT](../schemes/balanced/3x20x27_1143.txt.gz) · [Maple](maple/balanced/3x20x27_rank1143_tensor.mpl.gz) |
| ⟨3,20,28⟩ | **1188** | Q | XOR grid sum | [JSON](../schemes/balanced/3x20x28_m1188_Q.json.gz) · [TXT](../schemes/balanced/3x20x28_1188.txt.gz) · [Maple](maple/balanced/3x20x28_rank1188_tensor.mpl.gz) |
| ⟨3,20,31⟩ | **1311** | Q | XOR grid sum | [JSON](../schemes/balanced/3x20x31_m1311_Q.json.gz) · [TXT](../schemes/balanced/3x20x31_1311.txt.gz) · [Maple](maple/balanced/3x20x31_rank1311_tensor.mpl.gz) |
| ⟨3,20,32⟩ | **1344** | Q | XOR grid sum | [JSON](../schemes/balanced/3x20x32_m1344_Q.json.gz) · [TXT](../schemes/balanced/3x20x32_1344.txt.gz) · [Maple](maple/balanced/3x20x32_rank1344_tensor.mpl.gz) |

## Latin cube

[Construction notes](../construction/projected_grids/README.md#latin-cube)

| Format | Products | Class | Method | Coefficients |
|---|---:|---|---|---|
| ⟨3,8,27⟩ | **462** | Q | Latin cube | [JSON](../schemes/balanced/3x8x27_m462_Q.json.gz) · [TXT](../schemes/balanced/3x8x27_462.txt.gz) · [Maple](maple/balanced/3x8x27_rank462_tensor.mpl.gz) |

## Projected grids

[Construction notes](../construction/projected_grids/README.md#projected-grids)

| Format | Products | Class | Method | Coefficients |
|---|---:|---|---|---|
| ⟨4,4,15⟩ | **175** | Q | projected grid | [JSON](../schemes/balanced/4x4x15_m175_Q.json.gz) · [TXT](../schemes/balanced/4x4x15_175.txt.gz) · [Maple](maple/balanced/4x4x15_rank175_tensor.mpl.gz) |
| ⟨4,4,16⟩ | **182** | Q | projected grid | [JSON](../schemes/balanced/4x4x16_m182_Q.json.gz) · [TXT](../schemes/balanced/4x4x16_182.txt.gz) · [Maple](maple/balanced/4x4x16_rank182_tensor.mpl.gz) |
| ⟨4,4,17⟩ | **198** | Q | projected grid | [JSON](../schemes/balanced/4x4x17_m198_Q.json.gz) · [TXT](../schemes/balanced/4x4x17_198.txt.gz) · [Maple](maple/balanced/4x4x17_rank198_tensor.mpl.gz) |
| ⟨4,4,21⟩ | **243** | Q | projected grid | [JSON](../schemes/balanced/4x4x21_m243_Q.json.gz) · [TXT](../schemes/balanced/4x4x21_243.txt.gz) · [Maple](maple/balanced/4x4x21_rank243_tensor.mpl.gz) |
| ⟨4,4,25⟩ | **286** | Q | projected grid | [JSON](../schemes/balanced/4x4x25_m286_Q.json.gz) · [TXT](../schemes/balanced/4x4x25_286.txt.gz) · [Maple](maple/balanced/4x4x25_rank286_tensor.mpl.gz) |
| ⟨4,4,26⟩ | **297** | Q | projected grid | [JSON](../schemes/balanced/4x4x26_m297_Q.json.gz) · [TXT](../schemes/balanced/4x4x26_297.txt.gz) · [Maple](maple/balanced/4x4x26_rank297_tensor.mpl.gz) |
| ⟨4,4,27⟩ | **311** | Q | projected grid | [JSON](../schemes/balanced/4x4x27_m311_Q.json.gz) · [TXT](../schemes/balanced/4x4x27_311.txt.gz) · [Maple](maple/balanced/4x4x27_rank311_tensor.mpl.gz) |
| ⟨4,4,31⟩ | **357** | Q | projected grid | [JSON](../schemes/balanced/4x4x31_m357_Q.json.gz) · [TXT](../schemes/balanced/4x4x31_357.txt.gz) · [Maple](maple/balanced/4x4x31_rank357_tensor.mpl.gz) |
| ⟨4,4,32⟩ | **364** | Q | projected grid | [JSON](../schemes/balanced/4x4x32_m364_Q.json.gz) · [TXT](../schemes/balanced/4x4x32_364.txt.gz) · [Maple](maple/balanced/4x4x32_rank364_tensor.mpl.gz) |
| ⟨4,5,25⟩ | **350** | Q | projected grid | [JSON](../schemes/balanced/4x5x25_m350_Q.json.gz) · [TXT](../schemes/balanced/4x5x25_350.txt.gz) · [Maple](maple/balanced/4x5x25_rank350_tensor.mpl.gz) |
| ⟨4,5,27⟩ | **382** | Q | projected grid | [JSON](../schemes/balanced/4x5x27_m382_Q.json.gz) · [TXT](../schemes/balanced/4x5x27_382.txt.gz) · [Maple](maple/balanced/4x5x27_rank382_tensor.mpl.gz) |
| ⟨4,6,34⟩ | **573** | Q | projected grid | [JSON](../schemes/balanced/4x6x34_m573_Q.json.gz) · [TXT](../schemes/balanced/4x6x34_573.txt.gz) · [Maple](maple/balanced/4x6x34_rank573_tensor.mpl.gz) |
| ⟨4,6,35⟩ | **583** | Q | projected grid | [JSON](../schemes/balanced/4x6x35_m583_Q.json.gz) · [TXT](../schemes/balanced/4x6x35_583.txt.gz) · [Maple](maple/balanced/4x6x35_rank583_tensor.mpl.gz) |
| ⟨4,6,36⟩ | **592** | Q | projected grid | [JSON](../schemes/balanced/4x6x36_m592_Q.json.gz) · [TXT](../schemes/balanced/4x6x36_592.txt.gz) · [Maple](maple/balanced/4x6x36_rank592_tensor.mpl.gz) |

## Projections by edge partitions

[Construction notes](../construction/edge_groups/README.md)

| Format | Products | Class | Method | Coefficients |
|---|---:|---|---|---|
| ⟨4,8,61⟩ | **1342** | Q | edge restriction | [JSON](../schemes/balanced/4x8x61_m1342_Q.json.gz) · [TXT](../schemes/balanced/4x8x61_1342.txt.gz) · [Maple](maple/balanced/4x8x61_rank1342_tensor.mpl.gz) |
| ⟨4,8,62⟩ | **1353** | Q | edge restriction | [JSON](../schemes/balanced/4x8x62_m1353_Q.json.gz) · [TXT](../schemes/balanced/4x8x62_1353.txt.gz) · [Maple](maple/balanced/4x8x62_rank1353_tensor.mpl.gz) |
| ⟨4,8,63⟩ | **1364** | Q | edge restriction | [JSON](../schemes/balanced/4x8x63_m1364_Q.json.gz) · [TXT](../schemes/balanced/4x8x63_1364.txt.gz) · [Maple](maple/balanced/4x8x63_rank1364_tensor.mpl.gz) |
| ⟨4,8,64⟩ | **1375** | Q | edge partition | [JSON](../schemes/balanced/4x8x64_m1375_Q.json.gz) · [TXT](../schemes/balanced/4x8x64_1375.txt.gz) · [Maple](maple/balanced/4x8x64_rank1375_tensor.mpl.gz) |
| ⟨4,9,81⟩ | **1944** | Q | edge partition | [JSON](../schemes/balanced/4x9x81_m1944_Q.json.gz) · [TXT](../schemes/balanced/4x9x81_1944.txt.gz) · [Maple](maple/balanced/4x9x81_rank1944_tensor.mpl.gz) |

## Grid quotients and restrictions

[Construction notes](../construction/quotients/README.md)

| Format | Products | Class | Method | Coefficients |
|---|---:|---|---|---|
| ⟨3,8,19⟩ | **324** | Q | cube quotient | [JSON](../schemes/balanced/3x8x19_m324_Q.json.gz) · [TXT](../schemes/balanced/3x8x19_324.txt.gz) · [Maple](maple/balanced/3x8x19_rank324_tensor.mpl.gz) |
| ⟨3,8,21⟩ | **356** | Q | cube quotient | [JSON](../schemes/balanced/3x8x21_m356_Q.json.gz) · [TXT](../schemes/balanced/3x8x21_356.txt.gz) · [Maple](maple/balanced/3x8x21_rank356_tensor.mpl.gz) |
| ⟨3,8,22⟩ | **374** | Q | cube quotient | [JSON](../schemes/balanced/3x8x22_m374_Q.json.gz) · [TXT](../schemes/balanced/3x8x22_374.txt.gz) · [Maple](maple/balanced/3x8x22_rank374_tensor.mpl.gz) |
| ⟨3,8,23⟩ | **390** | Q | cube quotient | [JSON](../schemes/balanced/3x8x23_m390_Q.json.gz) · [TXT](../schemes/balanced/3x8x23_390.txt.gz) · [Maple](maple/balanced/3x8x23_rank390_tensor.mpl.gz) |
| ⟨4,7,46⟩ | **897** | Q | grid restriction | [JSON](../schemes/balanced/4x7x46_m897_Q.json.gz) · [TXT](../schemes/balanced/4x7x46_897.txt.gz) · [Maple](maple/balanced/4x7x46_rank897_tensor.mpl.gz) |
| ⟨4,7,47⟩ | **909** | Q | grid restriction | [JSON](../schemes/balanced/4x7x47_m909_Q.json.gz) · [TXT](../schemes/balanced/4x7x47_909.txt.gz) · [Maple](maple/balanced/4x7x47_rank909_tensor.mpl.gz) |
| ⟨4,7,48⟩ | **920** | Q | grid restriction | [JSON](../schemes/balanced/4x7x48_m920_Q.json.gz) · [TXT](../schemes/balanced/4x7x48_920.txt.gz) · [Maple](maple/balanced/4x7x48_rank920_tensor.mpl.gz) |
| ⟨4,7,49⟩ | **930** | Q | symmetric projection | [JSON](../schemes/balanced/4x7x49_m930_Q.json.gz) · [TXT](../schemes/balanced/4x7x49_930.txt.gz) · [Maple](maple/balanced/4x7x49_rank930_tensor.mpl.gz) |

## Sums from grid quotients

[Construction notes](../construction/quotients/README.md#block-sums)

| Format | Products | Class | Method | Coefficients |
|---|---:|---|---|---|
| ⟨3,11,18⟩ | **432** | Q | quotient sum | [JSON](../schemes/balanced/3x11x18_m432_Q.json.gz) · [TXT](../schemes/balanced/3x11x18_432.txt.gz) · [Maple](maple/balanced/3x11x18_rank432_tensor.mpl.gz) |
| ⟨3,11,19⟩ | **453** | Q | quotient sum | [JSON](../schemes/balanced/3x11x19_m453_Q.json.gz) · [TXT](../schemes/balanced/3x11x19_453.txt.gz) · [Maple](maple/balanced/3x11x19_rank453_tensor.mpl.gz) |
| ⟨3,11,21⟩ | **499** | Q | quotient sum | [JSON](../schemes/balanced/3x11x21_m499_Q.json.gz) · [TXT](../schemes/balanced/3x11x21_499.txt.gz) · [Maple](maple/balanced/3x11x21_rank499_tensor.mpl.gz) |
| ⟨3,11,22⟩ | **523** | Q | quotient sum | [JSON](../schemes/balanced/3x11x22_m523_Q.json.gz) · [TXT](../schemes/balanced/3x11x22_523.txt.gz) · [Maple](maple/balanced/3x11x22_rank523_tensor.mpl.gz) |
| ⟨3,12,18⟩ | **472** | Q | quotient sum | [JSON](../schemes/balanced/3x12x18_m472_Q.json.gz) · [TXT](../schemes/balanced/3x12x18_472.txt.gz) · [Maple](maple/balanced/3x12x18_rank472_tensor.mpl.gz) |
| ⟨3,12,19⟩ | **494** | Q | quotient sum | [JSON](../schemes/balanced/3x12x19_m494_Q.json.gz) · [TXT](../schemes/balanced/3x12x19_494.txt.gz) · [Maple](maple/balanced/3x12x19_rank494_tensor.mpl.gz) |
| ⟨3,12,21⟩ | **544** | Q | quotient sum | [JSON](../schemes/balanced/3x12x21_m544_Q.json.gz) · [TXT](../schemes/balanced/3x12x21_544.txt.gz) · [Maple](maple/balanced/3x12x21_rank544_tensor.mpl.gz) |
| ⟨3,12,22⟩ | **571** | Q | quotient sum | [JSON](../schemes/balanced/3x12x22_m571_Q.json.gz) · [TXT](../schemes/balanced/3x12x22_571.txt.gz) · [Maple](maple/balanced/3x12x22_rank571_tensor.mpl.gz) |
| ⟨3,12,23⟩ | **596** | Q | quotient sum | [JSON](../schemes/balanced/3x12x23_m596_Q.json.gz) · [TXT](../schemes/balanced/3x12x23_596.txt.gz) · [Maple](maple/balanced/3x12x23_rank596_tensor.mpl.gz) |
| ⟨3,12,24⟩ | **622** | Q | quotient sum | [JSON](../schemes/balanced/3x12x24_m622_Q.json.gz) · [TXT](../schemes/balanced/3x12x24_622.txt.gz) · [Maple](maple/balanced/3x12x24_rank622_tensor.mpl.gz) |
| ⟨3,13,18⟩ | **512** | Q | quotient sum | [JSON](../schemes/balanced/3x13x18_m512_Q.json.gz) · [TXT](../schemes/balanced/3x13x18_512.txt.gz) · [Maple](maple/balanced/3x13x18_rank512_tensor.mpl.gz) |
| ⟨3,13,19⟩ | **536** | Q | quotient sum | [JSON](../schemes/balanced/3x13x19_m536_Q.json.gz) · [TXT](../schemes/balanced/3x13x19_536.txt.gz) · [Maple](maple/balanced/3x13x19_rank536_tensor.mpl.gz) |
| ⟨3,13,20⟩ | **559** | Q | quotient sum | [JSON](../schemes/balanced/3x13x20_m559_Q.json.gz) · [TXT](../schemes/balanced/3x13x20_559.txt.gz) · [Maple](maple/balanced/3x13x20_rank559_tensor.mpl.gz) |
| ⟨3,13,21⟩ | **589** | Q | quotient sum | [JSON](../schemes/balanced/3x13x21_m589_Q.json.gz) · [TXT](../schemes/balanced/3x13x21_589.txt.gz) · [Maple](maple/balanced/3x13x21_rank589_tensor.mpl.gz) |
| ⟨3,13,22⟩ | **618** | Q | quotient sum | [JSON](../schemes/balanced/3x13x22_m618_Q.json.gz) · [TXT](../schemes/balanced/3x13x22_618.txt.gz) · [Maple](maple/balanced/3x13x22_rank618_tensor.mpl.gz) |
| ⟨3,13,23⟩ | **645** | Q | quotient sum | [JSON](../schemes/balanced/3x13x23_m645_Q.json.gz) · [TXT](../schemes/balanced/3x13x23_645.txt.gz) · [Maple](maple/balanced/3x13x23_rank645_tensor.mpl.gz) |
| ⟨3,13,25⟩ | **705** | Q | quotient sum | [JSON](../schemes/balanced/3x13x25_m705_Q.json.gz) · [TXT](../schemes/balanced/3x13x25_705.txt.gz) · [Maple](maple/balanced/3x13x25_rank705_tensor.mpl.gz) |
| ⟨3,14,20⟩ | **601** | Q | quotient sum | [JSON](../schemes/balanced/3x14x20_m601_Q.json.gz) · [TXT](../schemes/balanced/3x14x20_601.txt.gz) · [Maple](maple/balanced/3x14x20_rank601_tensor.mpl.gz) |
| ⟨3,14,21⟩ | **629** | Q | quotient sum | [JSON](../schemes/balanced/3x14x21_m629_Q.json.gz) · [TXT](../schemes/balanced/3x14x21_629.txt.gz) · [Maple](maple/balanced/3x14x21_rank629_tensor.mpl.gz) |
| ⟨3,14,22⟩ | **665** | Q | quotient sum | [JSON](../schemes/balanced/3x14x22_m665_Q.json.gz) · [TXT](../schemes/balanced/3x14x22_665.txt.gz) · [Maple](maple/balanced/3x14x22_rank665_tensor.mpl.gz) |
| ⟨3,14,23⟩ | **693** | Q | quotient sum | [JSON](../schemes/balanced/3x14x23_m693_Q.json.gz) · [TXT](../schemes/balanced/3x14x23_693.txt.gz) · [Maple](maple/balanced/3x14x23_rank693_tensor.mpl.gz) |
| ⟨3,14,25⟩ | **753** | Q | quotient sum | [JSON](../schemes/balanced/3x14x25_m753_Q.json.gz) · [TXT](../schemes/balanced/3x14x25_753.txt.gz) · [Maple](maple/balanced/3x14x25_rank753_tensor.mpl.gz) |
| ⟨3,15,18⟩ | **587** | Q | quotient sum | [JSON](../schemes/balanced/3x15x18_m587_Q.json.gz) · [TXT](../schemes/balanced/3x15x18_587.txt.gz) · [Maple](maple/balanced/3x15x18_rank587_tensor.mpl.gz) |
| ⟨3,15,19⟩ | **613** | Q | quotient sum | [JSON](../schemes/balanced/3x15x19_m613_Q.json.gz) · [TXT](../schemes/balanced/3x15x19_613.txt.gz) · [Maple](maple/balanced/3x15x19_rank613_tensor.mpl.gz) |
| ⟨3,15,21⟩ | **675** | Q | quotient sum | [JSON](../schemes/balanced/3x15x21_m675_Q.json.gz) · [TXT](../schemes/balanced/3x15x21_675.txt.gz) · [Maple](maple/balanced/3x15x21_rank675_tensor.mpl.gz) |
| ⟨3,15,22⟩ | **708** | Q | quotient sum | [JSON](../schemes/balanced/3x15x22_m708_Q.json.gz) · [TXT](../schemes/balanced/3x15x22_708.txt.gz) · [Maple](maple/balanced/3x15x22_rank708_tensor.mpl.gz) |
| ⟨3,15,23⟩ | **741** | Q | quotient sum | [JSON](../schemes/balanced/3x15x23_m741_Q.json.gz) · [TXT](../schemes/balanced/3x15x23_741.txt.gz) · [Maple](maple/balanced/3x15x23_rank741_tensor.mpl.gz) |
| ⟨3,15,25⟩ | **804** | Q | quotient sum | [JSON](../schemes/balanced/3x15x25_m804_Q.json.gz) · [TXT](../schemes/balanced/3x15x25_804.txt.gz) · [Maple](maple/balanced/3x15x25_rank804_tensor.mpl.gz) |
| ⟨3,16,19⟩ | **648** | Q | quotient sum | [JSON](../schemes/balanced/3x16x19_m648_Q.json.gz) · [TXT](../schemes/balanced/3x16x19_648.txt.gz) · [Maple](maple/balanced/3x16x19_rank648_tensor.mpl.gz) |
| ⟨3,16,21⟩ | **712** | Q | quotient sum | [JSON](../schemes/balanced/3x16x21_m712_Q.json.gz) · [TXT](../schemes/balanced/3x16x21_712.txt.gz) · [Maple](maple/balanced/3x16x21_rank712_tensor.mpl.gz) |
| ⟨3,16,22⟩ | **748** | Q | quotient sum | [JSON](../schemes/balanced/3x16x22_m748_Q.json.gz) · [TXT](../schemes/balanced/3x16x22_748.txt.gz) · [Maple](maple/balanced/3x16x22_rank748_tensor.mpl.gz) |
| ⟨3,16,23⟩ | **780** | Q | quotient sum | [JSON](../schemes/balanced/3x16x23_m780_Q.json.gz) · [TXT](../schemes/balanced/3x16x23_780.txt.gz) · [Maple](maple/balanced/3x16x23_rank780_tensor.mpl.gz) |
| ⟨3,16,24⟩ | **815** | Q | quotient sum | [JSON](../schemes/balanced/3x16x24_m815_Q.json.gz) · [TXT](../schemes/balanced/3x16x24_815.txt.gz) · [Maple](maple/balanced/3x16x24_rank815_tensor.mpl.gz) |
| ⟨3,16,25⟩ | **852** | Q | quotient sum | [JSON](../schemes/balanced/3x16x25_m852_Q.json.gz) · [TXT](../schemes/balanced/3x16x25_852.txt.gz) · [Maple](maple/balanced/3x16x25_rank852_tensor.mpl.gz) |
| ⟨3,16,26⟩ | **886** | Q | quotient sum | [JSON](../schemes/balanced/3x16x26_m886_Q.json.gz) · [TXT](../schemes/balanced/3x16x26_886.txt.gz) · [Maple](maple/balanced/3x16x26_rank886_tensor.mpl.gz) |
| ⟨3,16,27⟩ | **912** | Q | quotient sum | [JSON](../schemes/balanced/3x16x27_m912_Q.json.gz) · [TXT](../schemes/balanced/3x16x27_912.txt.gz) · [Maple](maple/balanced/3x16x27_rank912_tensor.mpl.gz) |
| ⟨3,16,28⟩ | **952** | Q | quotient sum | [JSON](../schemes/balanced/3x16x28_m952_Q.json.gz) · [TXT](../schemes/balanced/3x16x28_952.txt.gz) · [Maple](maple/balanced/3x16x28_rank952_tensor.mpl.gz) |
| ⟨3,16,29⟩ | **988** | Q | quotient sum | [JSON](../schemes/balanced/3x16x29_m988_Q.json.gz) · [TXT](../schemes/balanced/3x16x29_988.txt.gz) · [Maple](maple/balanced/3x16x29_rank988_tensor.mpl.gz) |
| ⟨3,16,30⟩ | **1020** | Q | quotient sum | [JSON](../schemes/balanced/3x16x30_m1020_Q.json.gz) · [TXT](../schemes/balanced/3x16x30_1020.txt.gz) · [Maple](maple/balanced/3x16x30_rank1020_tensor.mpl.gz) |
| ⟨3,16,31⟩ | **1055** | Q | quotient sum | [JSON](../schemes/balanced/3x16x31_m1055_Q.json.gz) · [TXT](../schemes/balanced/3x16x31_1055.txt.gz) · [Maple](maple/balanced/3x16x31_rank1055_tensor.mpl.gz) |
| ⟨3,18,18⟩ | **707** | Q | quotient sum | [JSON](../schemes/balanced/3x18x18_m707_Q.json.gz) · [TXT](../schemes/balanced/3x18x18_707.txt.gz) · [Maple](maple/balanced/3x18x18_rank707_tensor.mpl.gz) |
| ⟨3,18,19⟩ | **742** | Q | quotient sum | [JSON](../schemes/balanced/3x18x19_m742_Q.json.gz) · [TXT](../schemes/balanced/3x18x19_742.txt.gz) · [Maple](maple/balanced/3x18x19_rank742_tensor.mpl.gz) |
| ⟨3,18,23⟩ | **882** | Q | quotient sum | [JSON](../schemes/balanced/3x18x23_m882_Q.json.gz) · [TXT](../schemes/balanced/3x18x23_882.txt.gz) · [Maple](maple/balanced/3x18x23_rank882_tensor.mpl.gz) |
| ⟨3,18,26⟩ | **1002** | Q | quotient sum | [JSON](../schemes/balanced/3x18x26_m1002_Q.json.gz) · [TXT](../schemes/balanced/3x18x26_1002.txt.gz) · [Maple](maple/balanced/3x18x26_rank1002_tensor.mpl.gz) |
| ⟨3,19,19⟩ | **777** | Q | quotient sum | [JSON](../schemes/balanced/3x19x19_m777_Q.json.gz) · [TXT](../schemes/balanced/3x19x19_777.txt.gz) · [Maple](maple/balanced/3x19x19_rank777_tensor.mpl.gz) |
| ⟨3,19,21⟩ | **855** | Q | quotient sum | [JSON](../schemes/balanced/3x19x21_m855_Q.json.gz) · [TXT](../schemes/balanced/3x19x21_855.txt.gz) · [Maple](maple/balanced/3x19x21_rank855_tensor.mpl.gz) |
| ⟨3,19,22⟩ | **897** | Q | quotient sum | [JSON](../schemes/balanced/3x19x22_m897_Q.json.gz) · [TXT](../schemes/balanced/3x19x22_897.txt.gz) · [Maple](maple/balanced/3x19x22_rank897_tensor.mpl.gz) |
| ⟨3,19,24⟩ | **960** | Q | quotient sum | [JSON](../schemes/balanced/3x19x24_m960_Q.json.gz) · [TXT](../schemes/balanced/3x19x24_960.txt.gz) · [Maple](maple/balanced/3x19x24_rank960_tensor.mpl.gz) |
| ⟨3,19,25⟩ | **1011** | Q | quotient sum | [JSON](../schemes/balanced/3x19x25_m1011_Q.json.gz) · [TXT](../schemes/balanced/3x19x25_1011.txt.gz) · [Maple](maple/balanced/3x19x25_rank1011_tensor.mpl.gz) |
| ⟨3,19,26⟩ | **1051** | Q | quotient sum | [JSON](../schemes/balanced/3x19x26_m1051_Q.json.gz) · [TXT](../schemes/balanced/3x19x26_1051.txt.gz) · [Maple](maple/balanced/3x19x26_rank1051_tensor.mpl.gz) |
| ⟨3,19,27⟩ | **1089** | Q | quotient sum | [JSON](../schemes/balanced/3x19x27_m1089_Q.json.gz) · [TXT](../schemes/balanced/3x19x27_1089.txt.gz) · [Maple](maple/balanced/3x19x27_rank1089_tensor.mpl.gz) |
| ⟨3,19,29⟩ | **1172** | Q | quotient sum | [JSON](../schemes/balanced/3x19x29_m1172_Q.json.gz) · [TXT](../schemes/balanced/3x19x29_1172.txt.gz) · [Maple](maple/balanced/3x19x29_rank1172_tensor.mpl.gz) |
| ⟨3,19,30⟩ | **1214** | Q | quotient sum | [JSON](../schemes/balanced/3x19x30_m1214_Q.json.gz) · [TXT](../schemes/balanced/3x19x30_1214.txt.gz) · [Maple](maple/balanced/3x19x30_rank1214_tensor.mpl.gz) |
| ⟨3,19,31⟩ | **1249** | Q | quotient sum | [JSON](../schemes/balanced/3x19x31_m1249_Q.json.gz) · [TXT](../schemes/balanced/3x19x31_1249.txt.gz) · [Maple](maple/balanced/3x19x31_rank1249_tensor.mpl.gz) |
| ⟨3,20,21⟩ | **895** | Q | quotient sum | [JSON](../schemes/balanced/3x20x21_m895_Q.json.gz) · [TXT](../schemes/balanced/3x20x21_895.txt.gz) · [Maple](maple/balanced/3x20x21_rank895_tensor.mpl.gz) |
| ⟨3,20,22⟩ | **937** | Q | quotient sum | [JSON](../schemes/balanced/3x20x22_m937_Q.json.gz) · [TXT](../schemes/balanced/3x20x22_937.txt.gz) · [Maple](maple/balanced/3x20x22_rank937_tensor.mpl.gz) |
| ⟨3,20,29⟩ | **1231** | Q | quotient sum | [JSON](../schemes/balanced/3x20x29_m1231_Q.json.gz) · [TXT](../schemes/balanced/3x20x29_1231.txt.gz) · [Maple](maple/balanced/3x20x29_rank1231_tensor.mpl.gz) |
| ⟨3,20,30⟩ | **1273** | Q | quotient sum | [JSON](../schemes/balanced/3x20x30_m1273_Q.json.gz) · [TXT](../schemes/balanced/3x20x30_1273.txt.gz) · [Maple](maple/balanced/3x20x30_rank1273_tensor.mpl.gz) |
| ⟨3,21,21⟩ | **945** | Q | quotient sum | [JSON](../schemes/balanced/3x21x21_m945_Q.json.gz) · [TXT](../schemes/balanced/3x21x21_945.txt.gz) · [Maple](maple/balanced/3x21x21_rank945_tensor.mpl.gz) |
| ⟨3,21,22⟩ | **985** | Q | quotient sum | [JSON](../schemes/balanced/3x21x22_m985_Q.json.gz) · [TXT](../schemes/balanced/3x21x22_985.txt.gz) · [Maple](maple/balanced/3x21x22_rank985_tensor.mpl.gz) |
| ⟨3,21,23⟩ | **1031** | Q | quotient sum | [JSON](../schemes/balanced/3x21x23_m1031_Q.json.gz) · [TXT](../schemes/balanced/3x21x23_1031.txt.gz) · [Maple](maple/balanced/3x21x23_rank1031_tensor.mpl.gz) |
| ⟨3,21,24⟩ | **1068** | Q | quotient sum | [JSON](../schemes/balanced/3x21x24_m1068_Q.json.gz) · [TXT](../schemes/balanced/3x21x24_1068.txt.gz) · [Maple](maple/balanced/3x21x24_rank1068_tensor.mpl.gz) |
| ⟨3,21,28⟩ | **1251** | Q | quotient sum | [JSON](../schemes/balanced/3x21x28_m1251_Q.json.gz) · [TXT](../schemes/balanced/3x21x28_1251.txt.gz) · [Maple](maple/balanced/3x21x28_rank1251_tensor.mpl.gz) |
| ⟨3,21,29⟩ | **1301** | Q | quotient sum | [JSON](../schemes/balanced/3x21x29_m1301_Q.json.gz) · [TXT](../schemes/balanced/3x21x29_1301.txt.gz) · [Maple](maple/balanced/3x21x29_rank1301_tensor.mpl.gz) |
| ⟨3,21,30⟩ | **1341** | Q | quotient sum | [JSON](../schemes/balanced/3x21x30_m1341_Q.json.gz) · [TXT](../schemes/balanced/3x21x30_1341.txt.gz) · [Maple](maple/balanced/3x21x30_rank1341_tensor.mpl.gz) |
| ⟨3,22,22⟩ | **1039** | Q | quotient sum | [JSON](../schemes/balanced/3x22x22_m1039_Q.json.gz) · [TXT](../schemes/balanced/3x22x22_1039.txt.gz) · [Maple](maple/balanced/3x22x22_rank1039_tensor.mpl.gz) |
| ⟨3,23,23⟩ | **1131** | Q | quotient sum | [JSON](../schemes/balanced/3x23x23_m1131_Q.json.gz) · [TXT](../schemes/balanced/3x23x23_1131.txt.gz) · [Maple](maple/balanced/3x23x23_rank1131_tensor.mpl.gz) |
| ⟨3,23,24⟩ | **1168** | Q | quotient sum | [JSON](../schemes/balanced/3x23x24_m1168_Q.json.gz) · [TXT](../schemes/balanced/3x23x24_1168.txt.gz) · [Maple](maple/balanced/3x23x24_rank1168_tensor.mpl.gz) |
| ⟨3,23,26⟩ | **1272** | Q | quotient sum | [JSON](../schemes/balanced/3x23x26_m1272_Q.json.gz) · [TXT](../schemes/balanced/3x23x26_1272.txt.gz) · [Maple](maple/balanced/3x23x26_rank1272_tensor.mpl.gz) |
| ⟨3,23,28⟩ | **1365** | Q | quotient sum | [JSON](../schemes/balanced/3x23x28_m1365_Q.json.gz) · [TXT](../schemes/balanced/3x23x28_1365.txt.gz) · [Maple](maple/balanced/3x23x28_rank1365_tensor.mpl.gz) |
| ⟨3,23,29⟩ | **1421** | Q | quotient sum | [JSON](../schemes/balanced/3x23x29_m1421_Q.json.gz) · [TXT](../schemes/balanced/3x23x29_1421.txt.gz) · [Maple](maple/balanced/3x23x29_rank1421_tensor.mpl.gz) |
| ⟨3,23,30⟩ | **1467** | Q | quotient sum | [JSON](../schemes/balanced/3x23x30_m1467_Q.json.gz) · [TXT](../schemes/balanced/3x23x30_1467.txt.gz) · [Maple](maple/balanced/3x23x30_rank1467_tensor.mpl.gz) |
| ⟨3,23,32⟩ | **1542** | Q | quotient sum | [JSON](../schemes/balanced/3x23x32_m1542_Q.json.gz) · [TXT](../schemes/balanced/3x23x32_1542.txt.gz) · [Maple](maple/balanced/3x23x32_rank1542_tensor.mpl.gz) |
| ⟨3,24,24⟩ | **1222** | Q | quotient sum | [JSON](../schemes/balanced/3x24x24_m1222_Q.json.gz) · [TXT](../schemes/balanced/3x24x24_1222.txt.gz) · [Maple](maple/balanced/3x24x24_rank1222_tensor.mpl.gz) |
| ⟨3,24,27⟩ | **1367** | Q | quotient sum | [JSON](../schemes/balanced/3x24x27_m1367_Q.json.gz) · [TXT](../schemes/balanced/3x24x27_1367.txt.gz) · [Maple](maple/balanced/3x24x27_rank1367_tensor.mpl.gz) |
| ⟨3,24,28⟩ | **1416** | Q | quotient sum | [JSON](../schemes/balanced/3x24x28_m1416_Q.json.gz) · [TXT](../schemes/balanced/3x24x28_1416.txt.gz) · [Maple](maple/balanced/3x24x28_rank1416_tensor.mpl.gz) |
| ⟨3,24,30⟩ | **1512** | Q | quotient sum | [JSON](../schemes/balanced/3x24x30_m1512_Q.json.gz) · [TXT](../schemes/balanced/3x24x30_1512.txt.gz) · [Maple](maple/balanced/3x24x30_rank1512_tensor.mpl.gz) |
| ⟨3,24,31⟩ | **1560** | Q | quotient sum | [JSON](../schemes/balanced/3x24x31_m1560_Q.json.gz) · [TXT](../schemes/balanced/3x24x31_1560.txt.gz) · [Maple](maple/balanced/3x24x31_rank1560_tensor.mpl.gz) |
| ⟨3,24,32⟩ | **1620** | Q | quotient sum | [JSON](../schemes/balanced/3x24x32_m1620_Q.json.gz) · [TXT](../schemes/balanced/3x24x32_1620.txt.gz) · [Maple](maple/balanced/3x24x32_rank1620_tensor.mpl.gz) |
| ⟨3,25,25⟩ | **1338** | Q | quotient sum | [JSON](../schemes/balanced/3x25x25_m1338_Q.json.gz) · [TXT](../schemes/balanced/3x25x25_1338.txt.gz) · [Maple](maple/balanced/3x25x25_rank1338_tensor.mpl.gz) |
| ⟨3,27,27⟩ | **1540** | Q | quotient sum | [JSON](../schemes/balanced/3x27x27_m1540_Q.json.gz) · [TXT](../schemes/balanced/3x27x27_1540.txt.gz) · [Maple](maple/balanced/3x27x27_rank1540_tensor.mpl.gz) |
| ⟨8,19,21⟩ | **1945** | Q | quotient sum | [JSON](../schemes/balanced/8x19x21_m1945_Q.json.gz) · [TXT](../schemes/balanced/8x19x21_1945.txt.gz) · [Maple](maple/balanced/8x19x21_rank1945_tensor.mpl.gz) |
| ⟨19,21,28⟩ | **6073** | Q | quotient sum | [JSON](../schemes/balanced/19x21x28_m6073_Q.json.gz) · [TXT](../schemes/balanced/19x21x28_6073.txt.gz) · [Maple](maple/balanced/19x21x28_rank6073_tensor.mpl.gz) |

## Strassen on blocks

[Construction notes](../construction/derived/README.md#strassen-on-blocks)

| Format | Products | Class | Method | Coefficients |
|---|---:|---|---|---|
| ⟨12,17,32⟩ | **3720** | Q | block Strassen | [JSON](../schemes/balanced/12x17x32_m3720_Q.json.gz) · [TXT](../schemes/balanced/12x17x32_3720.txt.gz) · [Maple](maple/balanced/12x17x32_rank3720_tensor.mpl.gz) |
| ⟨13,14,32⟩ | **3343** | Q | block Strassen | [JSON](../schemes/balanced/13x14x32_m3343_Q.json.gz) · [TXT](../schemes/balanced/13x14x32_3343.txt.gz) · [Maple](maple/balanced/13x14x32_rank3343_tensor.mpl.gz) |
| ⟨14,14,29⟩ | **3292** | ZT | block Strassen | [JSON](../schemes/balanced/14x14x29_m3292_ZT.json.gz) · [TXT](../schemes/balanced/14x14x29_3292.txt.gz) · [Maple](maple/balanced/14x14x29_rank3292_tensor.mpl.gz) |
| ⟨17,17,23⟩ | **3817** | Q | block Strassen | [JSON](../schemes/balanced/17x17x23_m3817_Q.json.gz) · [TXT](../schemes/balanced/17x17x23_3817.txt.gz) · [Maple](maple/balanced/17x17x23_rank3817_tensor.mpl.gz) |
| ⟨17,24,28⟩ | **6280** | Q | block Strassen | [JSON](../schemes/balanced/17x24x28_m6280_Q.json.gz) · [TXT](../schemes/balanced/17x24x28_6280.txt.gz) · [Maple](maple/balanced/17x24x28_rank6280_tensor.mpl.gz) |
| ⟨17,25,25⟩ | **5954** | Q | block Strassen | [JSON](../schemes/balanced/17x25x25_m5954_Q.json.gz) · [TXT](../schemes/balanced/17x25x25_5954.txt.gz) · [Maple](maple/balanced/17x25x25_rank5954_tensor.mpl.gz) |
| ⟨17,25,32⟩ | **7400** | Q | block Strassen | [JSON](../schemes/balanced/17x25x32_m7400_Q.json.gz) · [TXT](../schemes/balanced/17x25x32_7400.txt.gz) · [Maple](maple/balanced/17x25x32_rank7400_tensor.mpl.gz) |
| ⟨17,26,32⟩ | **7704** | Q | block Strassen | [JSON](../schemes/balanced/17x26x32_m7704_Q.json.gz) · [TXT](../schemes/balanced/17x26x32_7704.txt.gz) · [Maple](maple/balanced/17x26x32_rank7704_tensor.mpl.gz) |
| ⟨17,28,29⟩ | **7648** | Q | block Strassen | [JSON](../schemes/balanced/17x28x29_m7648_Q.json.gz) · [TXT](../schemes/balanced/17x28x29_7648.txt.gz) · [Maple](maple/balanced/17x28x29_rank7648_tensor.mpl.gz) |
| ⟨17,28,31⟩ | **8076** | Q | block Strassen | [JSON](../schemes/balanced/17x28x31_m8076_Q.json.gz) · [TXT](../schemes/balanced/17x28x31_8076.txt.gz) · [Maple](maple/balanced/17x28x31_rank8076_tensor.mpl.gz) |
| ⟨17,29,32⟩ | **8550** | Q | block Strassen | [JSON](../schemes/balanced/17x29x32_m8550_Q.json.gz) · [TXT](../schemes/balanced/17x29x32_8550.txt.gz) · [Maple](maple/balanced/17x29x32_rank8550_tensor.mpl.gz) |
| ⟨18,31,32⟩ | **9433** | Q | block Strassen | [JSON](../schemes/balanced/18x31x32_m9433_Q.json.gz) · [TXT](../schemes/balanced/18x31x32_9433.txt.gz) · [Maple](maple/balanced/18x31x32_rank9433_tensor.mpl.gz) |
| ⟨19,25,31⟩ | **8099** | Q | block Strassen | [JSON](../schemes/balanced/19x25x31_m8099_Q.json.gz) · [TXT](../schemes/balanced/19x25x31_8099.txt.gz) · [Maple](maple/balanced/19x25x31_rank8099_tensor.mpl.gz) |
| ⟨19,26,31⟩ | **8433** | Q | block Strassen | [JSON](../schemes/balanced/19x26x31_m8433_Q.json.gz) · [TXT](../schemes/balanced/19x26x31_8433.txt.gz) · [Maple](maple/balanced/19x26x31_rank8433_tensor.mpl.gz) |
| ⟨19,26,32⟩ | **8605** | Q | block Strassen | [JSON](../schemes/balanced/19x26x32_m8605_Q.json.gz) · [TXT](../schemes/balanced/19x26x32_8605.txt.gz) · [Maple](maple/balanced/19x26x32_rank8605_tensor.mpl.gz) |
| ⟨19,28,31⟩ | **9071** | Q | block Strassen | [JSON](../schemes/balanced/19x28x31_m9071_Q.json.gz) · [TXT](../schemes/balanced/19x28x31_9071.txt.gz) · [Maple](maple/balanced/19x28x31_rank9071_tensor.mpl.gz) |
| ⟨19,31,32⟩ | **10158** | Q | block Strassen | [JSON](../schemes/balanced/19x31x32_m10158_Q.json.gz) · [TXT](../schemes/balanced/19x31x32_10158.txt.gz) · [Maple](maple/balanced/19x31x32_rank10158_tensor.mpl.gz) |
| ⟨19,32,32⟩ | **10372** | Q | block Strassen | [JSON](../schemes/balanced/19x32x32_m10372_Q.json.gz) · [TXT](../schemes/balanced/19x32x32_10372.txt.gz) · [Maple](maple/balanced/19x32x32_rank10372_tensor.mpl.gz) |
| ⟨20,31,32⟩ | **10678** | Q | block Strassen | [JSON](../schemes/balanced/20x31x32_m10678_Q.json.gz) · [TXT](../schemes/balanced/20x31x32_10678.txt.gz) · [Maple](maple/balanced/20x31x32_rank10678_tensor.mpl.gz) |
| ⟨21,32,32⟩ | **11340** | Q | block Strassen | [JSON](../schemes/balanced/21x32x32_m11340_Q.json.gz) · [TXT](../schemes/balanced/21x32x32_11340.txt.gz) · [Maple](maple/balanced/21x32x32_rank11340_tensor.mpl.gz) |

## Grouping and substitution

[Construction notes](../construction/derived/README.md#grouping-and-substitution)

| Format | Products | Class | Method | Coefficients |
|---|---:|---|---|---|
| ⟨8,16,23⟩ | **1791** | Q | shared outputs | [JSON](../schemes/balanced/8x16x23_m1791_Q.json.gz) · [TXT](../schemes/balanced/8x16x23_1791.txt.gz) · [Maple](maple/balanced/8x16x23_rank1791_tensor.mpl.gz) |
| ⟨13,16,32⟩ | **3824** | Q | unequal block substitution | [JSON](../schemes/balanced/13x16x32_m3824_Q.json.gz) · [TXT](../schemes/balanced/13x16x32_3824.txt.gz) · [Maple](maple/balanced/13x16x32_rank3824_tensor.mpl.gz) |
| ⟨16,22,26⟩ | **5150** | Q | subspace substitution | [JSON](../schemes/balanced/16x22x26_m5150_Q.json.gz) · [TXT](../schemes/balanced/16x22x26_5150.txt.gz) · [Maple](maple/balanced/16x22x26_rank5150_tensor.mpl.gz) |

## Axis splits and tensor products

[Construction notes](../construction/derived/README.md#axis-splits-and-tensor-products)

| Format | Products | Class | Method | Coefficients |
|---|---:|---|---|---|
| ⟨3,4,17⟩ | **152** | Q | axis split | [JSON](../schemes/balanced/3x4x17_m152_Q.json.gz) · [TXT](../schemes/balanced/3x4x17_152.txt.gz) · [Maple](maple/balanced/3x4x17_rank152_tensor.mpl.gz) |
| ⟨3,4,26⟩ | **232** | Q | axis split | [JSON](../schemes/balanced/3x4x26_m232_Q.json.gz) · [TXT](../schemes/balanced/3x4x26_232.txt.gz) · [Maple](maple/balanced/3x4x26_rank232_tensor.mpl.gz) |
| ⟨3,12,17⟩ | **448** | Q | axis split | [JSON](../schemes/balanced/3x12x17_m448_Q.json.gz) · [TXT](../schemes/balanced/3x12x17_448.txt.gz) · [Maple](maple/balanced/3x12x17_rank448_tensor.mpl.gz) |
| ⟨3,14,15⟩ | **462** | ZT | axis split | [JSON](../schemes/reduced/3x14x15_m462_ZT.json.gz) · [TXT](../schemes/reduced/3x14x15_462.txt.gz) · [Maple](maple/reduced/3x14x15_rank462_tensor.mpl.gz) |
| ⟨3,15,26⟩ | **839** | Q | axis split | [JSON](../schemes/balanced/3x15x26_m839_Q.json.gz) · [TXT](../schemes/balanced/3x15x26_839.txt.gz) · [Maple](maple/balanced/3x15x26_rank839_tensor.mpl.gz) |
| ⟨3,17,28⟩ | **1017** | Q | axis split | [JSON](../schemes/balanced/3x17x28_m1017_Q.json.gz) · [TXT](../schemes/balanced/3x17x28_1017.txt.gz) · [Maple](maple/balanced/3x17x28_rank1017_tensor.mpl.gz) |
| ⟨3,19,28⟩ | **1130** | Q | axis split | [JSON](../schemes/balanced/3x19x28_m1130_Q.json.gz) · [TXT](../schemes/balanced/3x19x28_1130.txt.gz) · [Maple](maple/balanced/3x19x28_rank1130_tensor.mpl.gz) |
| ⟨3,26,26⟩ | **1446** | Q | axis split | [JSON](../schemes/balanced/3x26x26_m1446_Q.json.gz) · [TXT](../schemes/balanced/3x26x26_1446.txt.gz) · [Maple](maple/balanced/3x26x26_rank1446_tensor.mpl.gz) |
| ⟨3,26,28⟩ | **1550** | Q | axis split | [JSON](../schemes/balanced/3x26x28_m1550_Q.json.gz) · [TXT](../schemes/balanced/3x26x28_1550.txt.gz) · [Maple](maple/balanced/3x26x28_rank1550_tensor.mpl.gz) |
| ⟨9,23,35⟩ | **4167** | Q | axis split | [JSON](../schemes/balanced/9x23x35_m4167_Q.json.gz) · [TXT](../schemes/balanced/9x23x35_4167.txt.gz) · [Maple](maple/balanced/9x23x35_rank4167_tensor.mpl.gz) |
| ⟨9,24,24⟩ | **2880** | Q | tensor product | [JSON](../schemes/balanced/9x24x24_m2880_Q.json.gz) · [TXT](../schemes/balanced/9x24x24_2880.txt.gz) · [Maple](maple/balanced/9x24x24_rank2880_tensor.mpl.gz) |
| ⟨9,24,32⟩ | **3888** | Q | tensor product | [JSON](../schemes/balanced/9x24x32_m3888_Q.json.gz) · [TXT](../schemes/balanced/9x24x32_3888.txt.gz) · [Maple](maple/balanced/9x24x32_rank3888_tensor.mpl.gz) |
| ⟨9,27,27⟩ | **3735** | Q | axis split | [JSON](../schemes/balanced/9x27x27_m3735_Q.json.gz) · [TXT](../schemes/balanced/9x27x27_3735.txt.gz) · [Maple](maple/balanced/9x27x27_rank3735_tensor.mpl.gz) |
| ⟨9,27,32⟩ | **4385** | Q | axis split | [JSON](../schemes/balanced/9x27x32_m4385_Q.json.gz) · [TXT](../schemes/balanced/9x27x32_4385.txt.gz) · [Maple](maple/balanced/9x27x32_rank4385_tensor.mpl.gz) |
| ⟨9,28,32⟩ | **4536** | Q | tensor product | [JSON](../schemes/balanced/9x28x32_m4536_Q.json.gz) · [TXT](../schemes/balanced/9x28x32_4536.txt.gz) · [Maple](maple/balanced/9x28x32_rank4536_tensor.mpl.gz) |
| ⟨9,32,32⟩ | **5184** | Q | tensor product | [JSON](../schemes/balanced/9x32x32_m5184_Q.json.gz) · [TXT](../schemes/balanced/9x32x32_5184.txt.gz) · [Maple](maple/balanced/9x32x32_rank5184_tensor.mpl.gz) |
| ⟨12,16,32⟩ | **3456** | Q | tensor product | [JSON](../schemes/balanced/12x16x32_m3456_Q.json.gz) · [TXT](../schemes/balanced/12x16x32_3456.txt.gz) · [Maple](maple/balanced/12x16x32_rank3456_tensor.mpl.gz) |
| ⟨14,14,20⟩ | **2352** | Q | axis split | [JSON](../schemes/balanced/14x14x20_m2352_Q.json.gz) · [TXT](../schemes/balanced/14x14x20_2352.txt.gz) · [Maple](maple/balanced/14x14x20_rank2352_tensor.mpl.gz) |
| ⟨14,14,21⟩ | **2475** | Q | axis split | [JSON](../schemes/balanced/14x14x21_m2475_Q.json.gz) · [TXT](../schemes/balanced/14x14x21_2475.txt.gz) · [Maple](maple/balanced/14x14x21_rank2475_tensor.mpl.gz) |
| ⟨16,16,28⟩ | **4028** | Q | axis split | [JSON](../schemes/balanced/16x16x28_m4028_Q.json.gz) · [TXT](../schemes/balanced/16x16x28_4028.txt.gz) · [Maple](maple/balanced/16x16x28_rank4028_tensor.mpl.gz) |
| ⟨16,16,29⟩ | **4185** | Q | axis split | [JSON](../schemes/balanced/16x16x29_m4185_Q.json.gz) · [TXT](../schemes/balanced/16x16x29_4185.txt.gz) · [Maple](maple/balanced/16x16x29_rank4185_tensor.mpl.gz) |
| ⟨16,27,32⟩ | **7488** | Q | tensor product | [JSON](../schemes/balanced/16x27x32_m7488_Q.json.gz) · [TXT](../schemes/balanced/16x27x32_7488.txt.gz) · [Maple](maple/balanced/16x27x32_rank7488_tensor.mpl.gz) |

## Shortened blocks

[Construction notes](../SHORTENED.md)

| Format | Products | Class | Method | Coefficients |
|---|---:|---|---|---|
| ⟨7,27,27⟩ | **3117** | Q | shortened blocks | [JSON](../schemes/balanced/7x27x27_m3117_Q.json.gz) · [TXT](../schemes/balanced/7x27x27_3117.txt.gz) · [Maple](maple/balanced/7x27x27_rank3117_tensor.mpl.gz) |
| ⟨16,24,29⟩ | **6078** | Q | shortened blocks | [JSON](../schemes/balanced/16x24x29_m6078_Q.json.gz) · [TXT](../schemes/balanced/16x24x29_6078.txt.gz) · [Maple](maple/balanced/16x24x29_rank6078_tensor.mpl.gz) |

## Unequal blocks

[Construction notes](../BLOCKS.md#earlier-block-plans)

| Format | Products | Class | Method | Coefficients |
|---|---:|---|---|---|
| ⟨6,21,31⟩ | **2290** | Q | unequal blocks | [JSON](../schemes/balanced/6x21x31_m2290_Q.json.gz) · [TXT](../schemes/balanced/6x21x31_2290.txt.gz) · [Maple](maple/balanced/6x21x31_rank2290_tensor.mpl.gz) |
| ⟨6,21,32⟩ | **2380** | Q | unequal blocks | [JSON](../schemes/balanced/6x21x32_m2380_Q.json.gz) · [TXT](../schemes/balanced/6x21x32_2380.txt.gz) · [Maple](maple/balanced/6x21x32_rank2380_tensor.mpl.gz) |
| ⟨6,24,31⟩ | **2619** | Q | unequal blocks | [JSON](../schemes/variants/6x24x31_m2619_Q.json.gz) · [TXT](../schemes/variants/6x24x31_2619.txt.gz) · [Maple](maple/variants/6x24x31_rank2619_tensor.mpl.gz) |
| ⟨6,24,32⟩ | **2718** | Q | unequal blocks | [JSON](../schemes/balanced/6x24x32_m2718_Q.json.gz) · [TXT](../schemes/balanced/6x24x32_2718.txt.gz) · [Maple](maple/balanced/6x24x32_rank2718_tensor.mpl.gz) |
| ⟨6,25,27⟩ | **2437** | Q | unequal blocks | [JSON](../schemes/balanced/6x25x27_m2437_Q.json.gz) · [TXT](../schemes/balanced/6x25x27_2437.txt.gz) · [Maple](maple/balanced/6x25x27_rank2437_tensor.mpl.gz) |
| ⟨6,25,30⟩ | **2660** | Q | unequal blocks | [JSON](../schemes/variants/6x25x30_m2660_Q.json.gz) · [TXT](../schemes/variants/6x25x30_2660.txt.gz) · [Maple](maple/variants/6x25x30_rank2660_tensor.mpl.gz) |
| ⟨6,26,27⟩ | **2545** | Q | unequal blocks | [JSON](../schemes/balanced/6x26x27_m2545_Q.json.gz) · [TXT](../schemes/balanced/6x26x27_2545.txt.gz) · [Maple](maple/balanced/6x26x27_rank2545_tensor.mpl.gz) |
| ⟨6,27,31⟩ | **2948** | Q | unequal blocks | [JSON](../schemes/balanced/6x27x31_m2948_Q.json.gz) · [TXT](../schemes/balanced/6x27x31_2948.txt.gz) · [Maple](maple/balanced/6x27x31_rank2948_tensor.mpl.gz) |
| ⟨6,27,32⟩ | **3065** | Q | unequal blocks | [JSON](../schemes/balanced/6x27x32_m3065_Q.json.gz) · [TXT](../schemes/balanced/6x27x32_3065.txt.gz) · [Maple](maple/balanced/6x27x32_rank3065_tensor.mpl.gz) |
| ⟨6,28,31⟩ | **3090** | ZT | unequal blocks | [JSON](../schemes/balanced/6x28x31_m3090_ZT.json.gz) · [TXT](../schemes/balanced/6x28x31_3090.txt.gz) · [Maple](maple/balanced/6x28x31_rank3090_tensor.mpl.gz) |
| ⟨6,28,32⟩ | **3180** | ZT | unequal blocks | [JSON](../schemes/balanced/6x28x32_m3180_ZT.json.gz) · [TXT](../schemes/balanced/6x28x32_3180.txt.gz) · [Maple](maple/balanced/6x28x32_rank3180_tensor.mpl.gz) |
| ⟨6,30,31⟩ | **3277** | Q | unequal blocks | [JSON](../schemes/balanced/6x30x31_m3277_Q.json.gz) · [TXT](../schemes/balanced/6x30x31_3277.txt.gz) · [Maple](maple/balanced/6x30x31_rank3277_tensor.mpl.gz) |
| ⟨6,31,32⟩ | **3534** | Z | unequal blocks | [JSON](../schemes/balanced/6x31x32_m3534_Z.json.gz) · [TXT](../schemes/balanced/6x31x32_3534.txt.gz) · [Maple](maple/balanced/6x31x32_rank3534_tensor.mpl.gz) |
| ⟨6,32,32⟩ | **3633** | Z | unequal blocks | [JSON](../schemes/balanced/6x32x32_m3633_Z.json.gz) · [TXT](../schemes/balanced/6x32x32_3633.txt.gz) · [Maple](maple/balanced/6x32x32_rank3633_tensor.mpl.gz) |
| ⟨7,13,20⟩ | **1185** | Q | unequal blocks | [JSON](../schemes/balanced/7x13x20_m1185_Q.json.gz) · [TXT](../schemes/balanced/7x13x20_1185.txt.gz) · [Maple](maple/balanced/7x13x20_rank1185_tensor.mpl.gz) |
| ⟨7,13,22⟩ | **1293** | Q | unequal blocks | [JSON](../schemes/balanced/7x13x22_m1293_Q.json.gz) · [TXT](../schemes/balanced/7x13x22_1293.txt.gz) · [Maple](maple/balanced/7x13x22_rank1293_tensor.mpl.gz) |
| ⟨7,13,23⟩ | **1349** | Q | unequal blocks | [JSON](../schemes/balanced/7x13x23_m1349_Q.json.gz) · [TXT](../schemes/balanced/7x13x23_1349.txt.gz) · [Maple](maple/balanced/7x13x23_rank1349_tensor.mpl.gz) |
| ⟨7,27,32⟩ | **3672** | Q | unequal blocks | [JSON](../schemes/balanced/7x27x32_m3672_Q.json.gz) · [TXT](../schemes/balanced/7x27x32_3672.txt.gz) · [Maple](maple/balanced/7x27x32_rank3672_tensor.mpl.gz) |
| ⟨7,28,31⟩ | **3686** | Q | unequal blocks | [JSON](../schemes/balanced/7x28x31_m3686_Q.json.gz) · [TXT](../schemes/balanced/7x28x31_3686.txt.gz) · [Maple](maple/balanced/7x28x31_rank3686_tensor.mpl.gz) |
| ⟨7,28,32⟩ | **3764** | Q | unequal blocks | [JSON](../schemes/balanced/7x28x32_m3764_Q.json.gz) · [TXT](../schemes/balanced/7x28x32_3764.txt.gz) · [Maple](maple/balanced/7x28x32_rank3764_tensor.mpl.gz) |
| ⟨8,16,17⟩ | **1344** | Q | unequal blocks | [JSON](../schemes/balanced/8x16x17_m1344_Q.json.gz) · [TXT](../schemes/balanced/8x16x17_1344.txt.gz) · [Maple](maple/balanced/8x16x17_rank1344_tensor.mpl.gz) |
| ⟨8,20,25⟩ | **2384** | Q | unequal blocks | [JSON](../schemes/balanced/8x20x25_m2384_Q.json.gz) · [TXT](../schemes/balanced/8x20x25_2384.txt.gz) · [Maple](maple/balanced/8x20x25_rank2384_tensor.mpl.gz) |
| ⟨8,20,29⟩ | **2768** | Q | unequal blocks | [JSON](../schemes/balanced/8x20x29_m2768_Q.json.gz) · [TXT](../schemes/balanced/8x20x29_2768.txt.gz) · [Maple](maple/balanced/8x20x29_rank2768_tensor.mpl.gz) |
| ⟨8,23,28⟩ | **3050** | Q | unequal blocks | [JSON](../schemes/balanced/8x23x28_m3050_Q.json.gz) · [TXT](../schemes/balanced/8x23x28_3050.txt.gz) · [Maple](maple/balanced/8x23x28_rank3050_tensor.mpl.gz) |
| ⟨8,25,28⟩ | **3280** | Q | unequal blocks | [JSON](../schemes/balanced/8x25x28_m3280_Q.json.gz) · [TXT](../schemes/balanced/8x25x28_3280.txt.gz) · [Maple](maple/balanced/8x25x28_rank3280_tensor.mpl.gz) |
| ⟨8,25,32⟩ | **3728** | Q | unequal blocks | [JSON](../schemes/balanced/8x25x32_m3728_Q.json.gz) · [TXT](../schemes/balanced/8x25x32_3728.txt.gz) · [Maple](maple/balanced/8x25x32_rank3728_tensor.mpl.gz) |
| ⟨8,26,31⟩ | **3752** | Q | unequal blocks | [JSON](../schemes/balanced/8x26x31_m3752_Q.json.gz) · [TXT](../schemes/balanced/8x26x31_3752.txt.gz) · [Maple](maple/balanced/8x26x31_rank3752_tensor.mpl.gz) |
| ⟨8,27,32⟩ | **3968** | Q | unequal blocks | [JSON](../schemes/balanced/8x27x32_m3968_Q.json.gz) · [TXT](../schemes/balanced/8x27x32_3968.txt.gz) · [Maple](maple/balanced/8x27x32_rank3968_tensor.mpl.gz) |
| ⟨8,28,29⟩ | **3760** | Q | unequal blocks | [JSON](../schemes/balanced/8x28x29_m3760_Q.json.gz) · [TXT](../schemes/balanced/8x28x29_3760.txt.gz) · [Maple](maple/balanced/8x28x29_rank3760_tensor.mpl.gz) |
| ⟨8,29,30⟩ | **3981** | Q | unequal blocks | [JSON](../schemes/balanced/8x29x30_m3981_Q.json.gz) · [TXT](../schemes/balanced/8x29x30_3981.txt.gz) · [Maple](maple/balanced/8x29x30_rank3981_tensor.mpl.gz) |
| ⟨8,30,31⟩ | **4214** | Z | unequal blocks | [JSON](../schemes/balanced/8x30x31_m4214_Z.json.gz) · [TXT](../schemes/balanced/8x30x31_4214.txt.gz) · [Maple](maple/balanced/8x30x31_rank4214_tensor.mpl.gz) |
| ⟨8,31,31⟩ | **4374** | Q | unequal blocks | [JSON](../schemes/balanced/8x31x31_m4374_Q.json.gz) · [TXT](../schemes/balanced/8x31x31_4374.txt.gz) · [Maple](maple/balanced/8x31x31_rank4374_tensor.mpl.gz) |
| ⟨9,19,27⟩ | **2673** | Q | unequal blocks | [JSON](../schemes/balanced/9x19x27_m2673_Q.json.gz) · [TXT](../schemes/balanced/9x19x27_2673.txt.gz) · [Maple](maple/balanced/9x19x27_rank2673_tensor.mpl.gz) |
| ⟨9,22,24⟩ | **2688** | Q | unequal blocks | [JSON](../schemes/balanced/9x22x24_m2688_Q.json.gz) · [TXT](../schemes/balanced/9x22x24_2688.txt.gz) · [Maple](maple/balanced/9x22x24_rank2688_tensor.mpl.gz) |
| ⟨9,24,28⟩ | **3368** | Q | unequal blocks | [JSON](../schemes/balanced/9x24x28_m3368_Q.json.gz) · [TXT](../schemes/balanced/9x24x28_3368.txt.gz) · [Maple](maple/balanced/9x24x28_rank3368_tensor.mpl.gz) |
| ⟨9,25,27⟩ | **3398** | Q | unequal blocks | [JSON](../schemes/balanced/9x25x27_m3398_Q.json.gz) · [TXT](../schemes/balanced/9x25x27_3398.txt.gz) · [Maple](maple/balanced/9x25x27_rank3398_tensor.mpl.gz) |
| ⟨9,27,31⟩ | **4242** | Q | unequal blocks | [JSON](../schemes/balanced/9x27x31_m4242_Q.json.gz) · [TXT](../schemes/balanced/9x27x31_4242.txt.gz) · [Maple](maple/balanced/9x27x31_rank4242_tensor.mpl.gz) |
| ⟨10,19,24⟩ | **2680** | Q | unequal blocks | [JSON](../schemes/balanced/10x19x24_m2680_Q.json.gz) · [TXT](../schemes/balanced/10x19x24_2680.txt.gz) · [Maple](maple/balanced/10x19x24_rank2680_tensor.mpl.gz) |
| ⟨12,12,22⟩ | **1843** | Q | unequal blocks | [JSON](../schemes/balanced/12x12x22_m1843_Q.json.gz) · [TXT](../schemes/balanced/12x12x22_1843.txt.gz) · [Maple](maple/balanced/12x12x22_rank1843_tensor.mpl.gz) |
| ⟨12,12,31⟩ | **2539** | Q | unequal blocks | [JSON](../schemes/balanced/12x12x31_m2539_Q.json.gz) · [TXT](../schemes/balanced/12x12x31_2539.txt.gz) · [Maple](maple/balanced/12x12x31_rank2539_tensor.mpl.gz) |
| ⟨12,13,22⟩ | **2047** | Q | unequal blocks | [JSON](../schemes/balanced/12x13x22_m2047_Q.json.gz) · [TXT](../schemes/balanced/12x13x22_2047.txt.gz) · [Maple](maple/balanced/12x13x22_rank2047_tensor.mpl.gz) |
| ⟨12,13,23⟩ | **2104** | Q | unequal blocks | [JSON](../schemes/balanced/12x13x23_m2104_Q.json.gz) · [TXT](../schemes/balanced/12x13x23_2104.txt.gz) · [Maple](maple/balanced/12x13x23_rank2104_tensor.mpl.gz) |
| ⟨12,13,24⟩ | **2144** | Q | unequal blocks | [JSON](../schemes/balanced/12x13x24_m2144_Q.json.gz) · [TXT](../schemes/balanced/12x13x24_2144.txt.gz) · [Maple](maple/balanced/12x13x24_rank2144_tensor.mpl.gz) |
| ⟨12,14,28⟩ | **2751** | Q | unequal blocks | [JSON](../schemes/balanced/12x14x28_m2751_Q.json.gz) · [TXT](../schemes/balanced/12x14x28_2751.txt.gz) · [Maple](maple/balanced/12x14x28_rank2751_tensor.mpl.gz) |
| ⟨12,16,25⟩ | **2736** | Q | unequal blocks | [JSON](../schemes/balanced/12x16x25_m2736_Q.json.gz) · [TXT](../schemes/balanced/12x16x25_2736.txt.gz) · [Maple](maple/balanced/12x16x25_rank2736_tensor.mpl.gz) |
| ⟨12,16,27⟩ | **2961** | Q | unequal blocks | [JSON](../schemes/balanced/12x16x27_m2961_Q.json.gz) · [TXT](../schemes/balanced/12x16x27_2961.txt.gz) · [Maple](maple/balanced/12x16x27_rank2961_tensor.mpl.gz) |
| ⟨12,17,28⟩ | **3280** | Q | unequal blocks | [JSON](../schemes/balanced/12x17x28_m3280_Q.json.gz) · [TXT](../schemes/balanced/12x17x28_3280.txt.gz) · [Maple](maple/balanced/12x17x28_rank3280_tensor.mpl.gz) |
| ⟨12,18,22⟩ | **2688** | Q | unequal blocks | [JSON](../schemes/balanced/12x18x22_m2688_Q.json.gz) · [TXT](../schemes/balanced/12x18x22_2688.txt.gz) · [Maple](maple/balanced/12x18x22_rank2688_tensor.mpl.gz) |
| ⟨12,18,25⟩ | **3042** | Q | unequal blocks | [JSON](../schemes/balanced/12x18x25_m3042_Q.json.gz) · [TXT](../schemes/balanced/12x18x25_3042.txt.gz) · [Maple](maple/balanced/12x18x25_rank3042_tensor.mpl.gz) |
| ⟨12,18,28⟩ | **3368** | Q | unequal blocks | [JSON](../schemes/balanced/12x18x28_m3368_Q.json.gz) · [TXT](../schemes/balanced/12x18x28_3368.txt.gz) · [Maple](maple/balanced/12x18x28_rank3368_tensor.mpl.gz) |
| ⟨12,19,24⟩ | **3104** | Q | unequal blocks | [JSON](../schemes/balanced/12x19x24_m3104_Q.json.gz) · [TXT](../schemes/balanced/12x19x24_3104.txt.gz) · [Maple](maple/balanced/12x19x24_rank3104_tensor.mpl.gz) |
| ⟨12,19,27⟩ | **3416** | Q | unequal blocks | [JSON](../schemes/balanced/12x19x27_m3416_Q.json.gz) · [TXT](../schemes/balanced/12x19x27_3416.txt.gz) · [Maple](maple/balanced/12x19x27_rank3416_tensor.mpl.gz) |
| ⟨12,19,30⟩ | **3825** | Q | unequal blocks | [JSON](../schemes/balanced/12x19x30_m3825_Q.json.gz) · [TXT](../schemes/balanced/12x19x30_3825.txt.gz) · [Maple](maple/balanced/12x19x30_rank3825_tensor.mpl.gz) |
| ⟨12,20,25⟩ | **3440** | Q | unequal blocks | [JSON](../schemes/balanced/12x20x25_m3440_Q.json.gz) · [TXT](../schemes/balanced/12x20x25_3440.txt.gz) · [Maple](maple/balanced/12x20x25_rank3440_tensor.mpl.gz) |
| ⟨13,16,16⟩ | **1984** | Q | unequal blocks | [JSON](../schemes/balanced/13x16x16_m1984_Q.json.gz) · [TXT](../schemes/balanced/13x16x16_1984.txt.gz) · [Maple](maple/balanced/13x16x16_rank1984_tensor.mpl.gz) |
| ⟨13,16,20⟩ | **2480** | Q | unequal blocks | [JSON](../schemes/balanced/13x16x20_m2480_Q.json.gz) · [TXT](../schemes/balanced/13x16x20_2480.txt.gz) · [Maple](maple/balanced/13x16x20_rank2480_tensor.mpl.gz) |
| ⟨13,16,22⟩ | **2722** | Q | unequal blocks | [JSON](../schemes/balanced/13x16x22_m2722_Q.json.gz) · [TXT](../schemes/balanced/13x16x22_2722.txt.gz) · [Maple](maple/balanced/13x16x22_rank2722_tensor.mpl.gz) |
| ⟨13,16,23⟩ | **2815** | Q | unequal blocks | [JSON](../schemes/balanced/13x16x23_m2815_Q.json.gz) · [TXT](../schemes/balanced/13x16x23_2815.txt.gz) · [Maple](maple/balanced/13x16x23_rank2815_tensor.mpl.gz) |
| ⟨13,16,24⟩ | **2880** | Q | unequal blocks | [JSON](../schemes/balanced/13x16x24_m2880_Q.json.gz) · [TXT](../schemes/balanced/13x16x24_2880.txt.gz) · [Maple](maple/balanced/13x16x24_rank2880_tensor.mpl.gz) |
| ⟨13,16,28⟩ | **3376** | Q | unequal blocks | [JSON](../schemes/balanced/13x16x28_m3376_Q.json.gz) · [TXT](../schemes/balanced/13x16x28_3376.txt.gz) · [Maple](maple/balanced/13x16x28_rank3376_tensor.mpl.gz) |
| ⟨13,18,27⟩ | **3653** | Q | unequal blocks | [JSON](../schemes/balanced/13x18x27_m3653_Q.json.gz) · [TXT](../schemes/balanced/13x18x27_3653.txt.gz) · [Maple](maple/balanced/13x18x27_rank3653_tensor.mpl.gz) |
| ⟨13,20,20⟩ | **3072** | Q | unequal blocks | [JSON](../schemes/balanced/13x20x20_m3072_Q.json.gz) · [TXT](../schemes/balanced/13x20x20_3072.txt.gz) · [Maple](maple/balanced/13x20x20_rank3072_tensor.mpl.gz) |
| ⟨13,20,28⟩ | **4192** | Q | unequal blocks | [JSON](../schemes/balanced/13x20x28_m4192_Q.json.gz) · [TXT](../schemes/balanced/13x20x28_4192.txt.gz) · [Maple](maple/balanced/13x20x28_rank4192_tensor.mpl.gz) |
| ⟨13,21,21⟩ | **3324** | Q | unequal blocks | [JSON](../schemes/balanced/13x21x21_m3324_Q.json.gz) · [TXT](../schemes/balanced/13x21x21_3324.txt.gz) · [Maple](maple/balanced/13x21x21_rank3324_tensor.mpl.gz) |
| ⟨13,27,28⟩ | **5544** | Q | unequal blocks | [JSON](../schemes/balanced/13x27x28_m5544_Q.json.gz) · [TXT](../schemes/balanced/13x27x28_5544.txt.gz) · [Maple](maple/balanced/13x27x28_rank5544_tensor.mpl.gz) |
| ⟨16,19,27⟩ | **4608** | Q | unequal blocks | [JSON](../schemes/balanced/16x19x27_m4608_Q.json.gz) · [TXT](../schemes/balanced/16x19x27_4608.txt.gz) · [Maple](maple/balanced/16x19x27_rank4608_tensor.mpl.gz) |
| ⟨16,20,29⟩ | **5216** | Q | unequal blocks | [JSON](../schemes/balanced/16x20x29_m5216_Q.json.gz) · [TXT](../schemes/balanced/16x20x29_5216.txt.gz) · [Maple](maple/balanced/16x20x29_rank5216_tensor.mpl.gz) |
| ⟨16,21,28⟩ | **5296** | Q | unequal blocks | [JSON](../schemes/balanced/16x21x28_m5296_Q.json.gz) · [TXT](../schemes/balanced/16x21x28_5296.txt.gz) · [Maple](maple/balanced/16x21x28_rank5296_tensor.mpl.gz) |
| ⟨16,22,25⟩ | **4976** | Q | unequal blocks | [JSON](../schemes/balanced/16x22x25_m4976_Q.json.gz) · [TXT](../schemes/balanced/16x22x25_4976.txt.gz) · [Maple](maple/balanced/16x22x25_rank4976_tensor.mpl.gz) |
| ⟨16,25,28⟩ | **6228** | Q | unequal blocks | [JSON](../schemes/balanced/16x25x28_m6228_Q.json.gz) · [TXT](../schemes/balanced/16x25x28_6228.txt.gz) · [Maple](maple/balanced/16x25x28_rank6228_tensor.mpl.gz) |
| ⟨16,30,31⟩ | **8070** | Q | unequal blocks | [JSON](../schemes/balanced/16x30x31_m8070_Q.json.gz) · [TXT](../schemes/balanced/16x30x31_8070.txt.gz) · [Maple](maple/balanced/16x30x31_rank8070_tensor.mpl.gz) |
| ⟨17,20,28⟩ | **5360** | Q | unequal blocks | [JSON](../schemes/balanced/17x20x28_m5360_Q.json.gz) · [TXT](../schemes/balanced/17x20x28_5360.txt.gz) · [Maple](maple/balanced/17x20x28_rank5360_tensor.mpl.gz) |
| ⟨17,29,31⟩ | **8368** | Q | unequal blocks | [JSON](../schemes/balanced/17x29x31_m8368_Q.json.gz) · [TXT](../schemes/balanced/17x29x31_8368.txt.gz) · [Maple](maple/balanced/17x29x31_rank8368_tensor.mpl.gz) |
| ⟨17,30,32⟩ | **8800** | Q | unequal blocks | [JSON](../schemes/balanced/17x30x32_m8800_Q.json.gz) · [TXT](../schemes/balanced/17x30x32_8800.txt.gz) · [Maple](maple/balanced/17x30x32_rank8800_tensor.mpl.gz) |
| ⟨18,30,31⟩ | **8919** | Q | unequal blocks | [JSON](../schemes/balanced/18x30x31_m8919_Q.json.gz) · [TXT](../schemes/balanced/18x30x31_8919.txt.gz) · [Maple](maple/balanced/18x30x31_rank8919_tensor.mpl.gz) |
| ⟨18,30,32⟩ | **9109** | Q | unequal blocks | [JSON](../schemes/balanced/18x30x32_m9109_Q.json.gz) · [TXT](../schemes/balanced/18x30x32_9109.txt.gz) · [Maple](maple/balanced/18x30x32_rank9109_tensor.mpl.gz) |
| ⟨19,24,30⟩ | **7360** | Q | unequal blocks | [JSON](../schemes/balanced/19x24x30_m7360_Q.json.gz) · [TXT](../schemes/balanced/19x24x30_7360.txt.gz) · [Maple](maple/balanced/19x24x30_rank7360_tensor.mpl.gz) |
| ⟨19,27,30⟩ | **8350** | Q | unequal blocks | [JSON](../schemes/balanced/19x27x30_m8350_Q.json.gz) · [TXT](../schemes/balanced/19x27x30_8350.txt.gz) · [Maple](maple/balanced/19x27x30_rank8350_tensor.mpl.gz) |
| ⟨19,28,28⟩ | **8224** | Q | unequal blocks | [JSON](../schemes/balanced/19x28x28_m8224_Q.json.gz) · [TXT](../schemes/balanced/19x28x28_8224.txt.gz) · [Maple](maple/balanced/19x28x28_rank8224_tensor.mpl.gz) |
| ⟨19,30,32⟩ | **9835** | Q | unequal blocks | [JSON](../schemes/balanced/19x30x32_m9835_Q.json.gz) · [TXT](../schemes/balanced/19x30x32_9835.txt.gz) · [Maple](maple/balanced/19x30x32_rank9835_tensor.mpl.gz) |
| ⟨20,25,28⟩ | **7616** | Q | unequal blocks | [JSON](../schemes/balanced/20x25x28_m7616_Q.json.gz) · [TXT](../schemes/balanced/20x25x28_7616.txt.gz) · [Maple](maple/balanced/20x25x28_rank7616_tensor.mpl.gz) |
| ⟨20,25,32⟩ | **8680** | Q | unequal blocks | [JSON](../schemes/balanced/20x25x32_m8680_Q.json.gz) · [TXT](../schemes/balanced/20x25x32_8680.txt.gz) · [Maple](maple/balanced/20x25x32_rank8680_tensor.mpl.gz) |
| ⟨20,30,31⟩ | **10020** | ZT | unequal blocks | [JSON](../schemes/balanced/20x30x31_m10020_ZT.json.gz) · [TXT](../schemes/balanced/20x30x31_10020.txt.gz) · [Maple](maple/balanced/20x30x31_rank10020_tensor.mpl.gz) |
| ⟨22,32,32⟩ | **11828** | Q | unequal blocks | [JSON](../schemes/balanced/22x32x32_m11828_Q.json.gz) · [TXT](../schemes/balanced/22x32x32_11828.txt.gz) · [Maple](maple/balanced/22x32x32_rank11828_tensor.mpl.gz) |

## Folded blocks and subspaces

[Construction notes](../BLOCKS.md#earlier-block-plans)

| Format | Products | Class | Method | Coefficients |
|---|---:|---|---|---|
| ⟨7,8,11⟩ | **421** | Q | folded | [JSON](../schemes/balanced/7x8x11_m421_Q.json.gz) · [TXT](../schemes/balanced/7x8x11_421.txt.gz) · [Maple](maple/balanced/7x8x11_rank421_tensor.mpl.gz) |
| ⟨7,8,12⟩ | **450** | Q | folded | [JSON](../schemes/reduced/7x8x12_m450_Q.json.gz) · [TXT](../schemes/reduced/7x8x12_450.txt.gz) · [Maple](maple/reduced/7x8x12_rank450_tensor.mpl.gz) |
| ⟨7,8,13⟩ | **494** | Q | folded | [JSON](../schemes/balanced/7x8x13_m494_Q.json.gz) · [TXT](../schemes/balanced/7x8x13_494.txt.gz) · [Maple](maple/balanced/7x8x13_rank494_tensor.mpl.gz) |
| ⟨8,8,11⟩ | **471** | Q | folded | [JSON](../schemes/balanced/8x8x11_m471_Q.json.gz) · [TXT](../schemes/balanced/8x8x11_471.txt.gz) · [Maple](maple/balanced/8x8x11_rank471_tensor.mpl.gz) |
| ⟨11,14,32⟩ | **2950** | ZT | folded | [JSON](../schemes/balanced/11x14x32_m2950_ZT.json.gz) · [TXT](../schemes/balanced/11x14x32_2950.txt.gz) · [Maple](maple/balanced/11x14x32_rank2950_tensor.mpl.gz) |
| ⟨14,14,31⟩ | **3433** | ZT | folded | [JSON](../schemes/balanced/14x14x31_m3433_ZT.json.gz) · [TXT](../schemes/balanced/14x14x31_3433.txt.gz) · [Maple](maple/balanced/14x14x31_rank3433_tensor.mpl.gz) |
| ⟨15,28,28⟩ | **6513** | ZT | subspace | [JSON](../schemes/balanced/15x28x28_m6513_ZT.json.gz) · [TXT](../schemes/balanced/15x28x28_6513.txt.gz) · [Maple](maple/balanced/15x28x28_rank6513_tensor.mpl.gz) |
| ⟨16,18,22⟩ | **3618** | Q | subspace | [JSON](../schemes/balanced/16x18x22_m3618_Q.json.gz) · [TXT](../schemes/balanced/16x18x22_3618.txt.gz) · [Maple](maple/balanced/16x18x22_rank3618_tensor.mpl.gz) |
| ⟨16,19,21⟩ | **3654** | Q | subspace | [JSON](../schemes/balanced/16x19x21_m3654_Q.json.gz) · [TXT](../schemes/balanced/16x19x21_3654.txt.gz) · [Maple](maple/balanced/16x19x21_rank3654_tensor.mpl.gz) |
| ⟨16,20,27⟩ | **4824** | Q | subspace | [JSON](../schemes/balanced/16x20x27_m4824_Q.json.gz) · [TXT](../schemes/balanced/16x20x27_4824.txt.gz) · [Maple](maple/balanced/16x20x27_rank4824_tensor.mpl.gz) |
| ⟨16,22,27⟩ | **5256** | Q | subspace | [JSON](../schemes/balanced/16x22x27_m5256_Q.json.gz) · [TXT](../schemes/balanced/16x22x27_5256.txt.gz) · [Maple](maple/balanced/16x22x27_rank5256_tensor.mpl.gz) |
| ⟨16,22,29⟩ | **5705** | Q | subspace | [JSON](../schemes/balanced/16x22x29_m5705_Q.json.gz) · [TXT](../schemes/balanced/16x22x29_5705.txt.gz) · [Maple](maple/balanced/16x22x29_rank5705_tensor.mpl.gz) |

## Grouped products

[Construction notes](../GROUPED.md)

| Format | Products | Class | Method | Coefficients |
|---|---:|---|---|---|
| ⟨5,12,17⟩ | **688** | Q | grouped blocks | [JSON](../schemes/balanced/5x12x17_m688_Q.json.gz) · [TXT](../schemes/balanced/5x12x17_688.txt.gz) · [Maple](maple/balanced/5x12x17_rank688_tensor.mpl.gz) |
| ⟨5,18,22⟩ | **1290** | Q | grouped blocks | [JSON](../schemes/balanced/5x18x22_m1290_Q.json.gz) · [TXT](../schemes/balanced/5x18x22_1290.txt.gz) · [Maple](maple/balanced/5x18x22_rank1290_tensor.mpl.gz) |
| ⟨5,19,22⟩ | **1378** | Q | grouped blocks | [JSON](../schemes/balanced/5x19x22_m1378_Q.json.gz) · [TXT](../schemes/balanced/5x19x22_1378.txt.gz) · [Maple](maple/balanced/5x19x22_rank1378_tensor.mpl.gz) |
| ⟨5,20,22⟩ | **1437** | Q | grouped blocks | [JSON](../schemes/balanced/5x20x22_m1437_Q.json.gz) · [TXT](../schemes/balanced/5x20x22_1437.txt.gz) · [Maple](maple/balanced/5x20x22_rank1437_tensor.mpl.gz) |
| ⟨5,21,22⟩ | **1509** | Q | grouped blocks | [JSON](../schemes/balanced/5x21x22_m1509_Q.json.gz) · [TXT](../schemes/balanced/5x21x22_1509.txt.gz) · [Maple](maple/balanced/5x21x22_rank1509_tensor.mpl.gz) |
| ⟨5,22,27⟩ | **1920** | Q | grouped blocks | [JSON](../schemes/balanced/5x22x27_m1920_Q.json.gz) · [TXT](../schemes/balanced/5x22x27_1920.txt.gz) · [Maple](maple/balanced/5x22x27_rank1920_tensor.mpl.gz) |
| ⟨5,22,28⟩ | **1978** | Q | grouped blocks | [JSON](../schemes/balanced/5x22x28_m1978_Q.json.gz) · [TXT](../schemes/balanced/5x22x28_1978.txt.gz) · [Maple](maple/balanced/5x22x28_rank1978_tensor.mpl.gz) |
| ⟨7,11,16⟩ | **816** | Z | grouped blocks | [JSON](../schemes/balanced/7x11x16_m816_Z.json.gz) · [TXT](../schemes/balanced/7x11x16_816.txt.gz) · [Maple](maple/balanced/7x11x16_rank816_tensor.mpl.gz) |
| ⟨7,11,18⟩ | **893** | Q | grouped blocks | [JSON](../schemes/balanced/7x11x18_m893_Q.json.gz) · [TXT](../schemes/balanced/7x11x18_893.txt.gz) · [Maple](maple/balanced/7x11x18_rank893_tensor.mpl.gz) |
| ⟨7,11,21⟩ | **1048** | Q | grouped blocks | [JSON](../schemes/balanced/7x11x21_m1048_Q.json.gz) · [TXT](../schemes/balanced/7x11x21_1048.txt.gz) · [Maple](maple/balanced/7x11x21_rank1048_tensor.mpl.gz) |
| ⟨7,16,22⟩ | **1546** | Q | grouped blocks | [JSON](../schemes/balanced/7x16x22_m1546_Q.json.gz) · [TXT](../schemes/balanced/7x16x22_1546.txt.gz) · [Maple](maple/balanced/7x16x22_rank1546_tensor.mpl.gz) |
| ⟨7,16,27⟩ | **1884** | Q | grouped blocks | [JSON](../schemes/balanced/7x16x27_m1884_Q.json.gz) · [TXT](../schemes/balanced/7x16x27_1884.txt.gz) · [Maple](maple/balanced/7x16x27_rank1884_tensor.mpl.gz) |
| ⟨7,16,28⟩ | **1950** | Q | grouped blocks | [JSON](../schemes/balanced/7x16x28_m1950_Q.json.gz) · [TXT](../schemes/balanced/7x16x28_1950.txt.gz) · [Maple](maple/balanced/7x16x28_rank1950_tensor.mpl.gz) |
| ⟨7,20,22⟩ | **1938** | Z | grouped blocks | [JSON](../schemes/balanced/7x20x22_m1938_Z.json.gz) · [TXT](../schemes/balanced/7x20x22_1938.txt.gz) · [Maple](maple/balanced/7x20x22_rank1938_tensor.mpl.gz) |
| ⟨8,9,23⟩ | **1020** | Q | grouped products | [JSON](../schemes/balanced/8x9x23_m1020_Q.json.gz) · [TXT](../schemes/balanced/8x9x23_1020.txt.gz) · [Maple](maple/balanced/8x9x23_rank1020_tensor.mpl.gz) |
| ⟨8,9,25⟩ | **1110** | Q | grouped products | [JSON](../schemes/balanced/8x9x25_m1110_Q.json.gz) · [TXT](../schemes/balanced/8x9x25_1110.txt.gz) · [Maple](maple/balanced/8x9x25_rank1110_tensor.mpl.gz) |
| ⟨8,9,27⟩ | **1185** | Q | grouped blocks | [JSON](../schemes/variants/8x9x27_m1185_Q.json.gz) · [TXT](../schemes/variants/8x9x27_1185.txt.gz) · [Maple](maple/variants/8x9x27_rank1185_tensor.mpl.gz) |
| ⟨8,11,19⟩ | **1057** | Q | grouped blocks | [JSON](../schemes/balanced/8x11x19_m1057_Q.json.gz) · [TXT](../schemes/balanced/8x11x19_1057.txt.gz) · [Maple](maple/balanced/8x11x19_rank1057_tensor.mpl.gz) |
| ⟨8,13,17⟩ | **1122** | Q | grouped products | [JSON](../schemes/balanced/8x13x17_m1122_Q.json.gz) · [TXT](../schemes/balanced/8x13x17_1122.txt.gz) · [Maple](maple/balanced/8x13x17_rank1122_tensor.mpl.gz) |
| ⟨8,13,18⟩ | **1158** | Q | grouped products | [JSON](../schemes/balanced/8x13x18_m1158_Q.json.gz) · [TXT](../schemes/balanced/8x13x18_1158.txt.gz) · [Maple](maple/balanced/8x13x18_rank1158_tensor.mpl.gz) |
| ⟨8,13,19⟩ | **1251** | Q | grouped products | [JSON](../schemes/balanced/8x13x19_m1251_Q.json.gz) · [TXT](../schemes/balanced/8x13x19_1251.txt.gz) · [Maple](maple/balanced/8x13x19_rank1251_tensor.mpl.gz) |
| ⟨8,13,20⟩ | **1307** | Q | grouped products | [JSON](../schemes/balanced/8x13x20_m1307_Q.json.gz) · [TXT](../schemes/balanced/8x13x20_1307.txt.gz) · [Maple](maple/balanced/8x13x20_rank1307_tensor.mpl.gz) |
| ⟨8,14,23⟩ | **1603** | Q | grouped products | [JSON](../schemes/balanced/8x14x23_m1603_Q.json.gz) · [TXT](../schemes/balanced/8x14x23_1603.txt.gz) · [Maple](maple/balanced/8x14x23_rank1603_tensor.mpl.gz) |
| ⟨8,14,24⟩ | **1645** | Z | grouped products | [JSON](../schemes/balanced/8x14x24_m1645_Z.json.gz) · [TXT](../schemes/balanced/8x14x24_1645.txt.gz) · [Maple](maple/balanced/8x14x24_rank1645_tensor.mpl.gz) |
| ⟨8,14,28⟩ | **1916** | Q | grouped products | [JSON](../schemes/balanced/8x14x28_m1916_Q.json.gz) · [TXT](../schemes/balanced/8x14x28_1916.txt.gz) · [Maple](maple/balanced/8x14x28_rank1916_tensor.mpl.gz) |
| ⟨8,15,17⟩ | **1275** | Q | grouped products | [JSON](../schemes/balanced/8x15x17_m1275_Q.json.gz) · [TXT](../schemes/balanced/8x15x17_1275.txt.gz) · [Maple](maple/balanced/8x15x17_rank1275_tensor.mpl.gz) |
| ⟨8,15,19⟩ | **1422** | Q | grouped products | [JSON](../schemes/balanced/8x15x19_m1422_Q.json.gz) · [TXT](../schemes/balanced/8x15x19_1422.txt.gz) · [Maple](maple/balanced/8x15x19_rank1422_tensor.mpl.gz) |
| ⟨8,15,22⟩ | **1622** | Z | grouped products | [JSON](../schemes/balanced/8x15x22_m1622_Z.json.gz) · [TXT](../schemes/balanced/8x15x22_1622.txt.gz) · [Maple](maple/balanced/8x15x22_rank1622_tensor.mpl.gz) |
| ⟨8,15,23⟩ | **1683** | Z | grouped products | [JSON](../schemes/balanced/8x15x23_m1683_Z.json.gz) · [TXT](../schemes/balanced/8x15x23_1683.txt.gz) · [Maple](maple/balanced/8x15x23_rank1683_tensor.mpl.gz) |
| ⟨8,15,25⟩ | **1815** | Z | grouped products | [JSON](../schemes/balanced/8x15x25_m1815_Z.json.gz) · [TXT](../schemes/balanced/8x15x25_1815.txt.gz) · [Maple](maple/balanced/8x15x25_rank1815_tensor.mpl.gz) |
| ⟨8,16,27⟩ | **2070** | Q | grouped products | [JSON](../schemes/balanced/8x16x27_m2070_Q.json.gz) · [TXT](../schemes/balanced/8x16x27_2070.txt.gz) · [Maple](maple/balanced/8x16x27_rank2070_tensor.mpl.gz) |
| ⟨8,16,29⟩ | **2221** | Q | grouped blocks | [JSON](../schemes/balanced/8x16x29_m2221_Q.json.gz) · [TXT](../schemes/balanced/8x16x29_2221.txt.gz) · [Maple](maple/balanced/8x16x29_rank2221_tensor.mpl.gz) |
| ⟨8,17,20⟩ | **1664** | Z | grouped products | [JSON](../schemes/balanced/8x17x20_m1664_Z.json.gz) · [TXT](../schemes/balanced/8x17x20_1664.txt.gz) · [Maple](maple/balanced/8x17x20_rank1664_tensor.mpl.gz) |
| ⟨8,17,21⟩ | **1740** | Q | grouped products | [JSON](../schemes/balanced/8x17x21_m1740_Q.json.gz) · [TXT](../schemes/balanced/8x17x21_1740.txt.gz) · [Maple](maple/balanced/8x17x21_rank1740_tensor.mpl.gz) |
| ⟨8,17,23⟩ | **1915** | Q | grouped products | [JSON](../schemes/balanced/8x17x23_m1915_Q.json.gz) · [TXT](../schemes/balanced/8x17x23_1915.txt.gz) · [Maple](maple/balanced/8x17x23_rank1915_tensor.mpl.gz) |
| ⟨8,17,27⟩ | **2226** | Q | grouped products | [JSON](../schemes/balanced/8x17x27_m2226_Q.json.gz) · [TXT](../schemes/balanced/8x17x27_2226.txt.gz) · [Maple](maple/balanced/8x17x27_rank2226_tensor.mpl.gz) |
| ⟨8,17,28⟩ | **2295** | Q | grouped products | [JSON](../schemes/balanced/8x17x28_m2295_Q.json.gz) · [TXT](../schemes/balanced/8x17x28_2295.txt.gz) · [Maple](maple/balanced/8x17x28_rank2295_tensor.mpl.gz) |
| ⟨8,18,22⟩ | **1911** | Q | grouped products | [JSON](../schemes/balanced/8x18x22_m1911_Q.json.gz) · [TXT](../schemes/balanced/8x18x22_1911.txt.gz) · [Maple](maple/balanced/8x18x22_rank1911_tensor.mpl.gz) |
| ⟨8,19,20⟩ | **1847** | Z | grouped products | [JSON](../schemes/balanced/8x19x20_m1847_Z.json.gz) · [TXT](../schemes/balanced/8x19x20_1847.txt.gz) · [Maple](maple/balanced/8x19x20_rank1847_tensor.mpl.gz) |
| ⟨8,21,21⟩ | **2130** | Q | grouped products | [JSON](../schemes/balanced/8x21x21_m2130_Q.json.gz) · [TXT](../schemes/balanced/8x21x21_2130.txt.gz) · [Maple](maple/balanced/8x21x21_rank2130_tensor.mpl.gz) |
| ⟨8,21,28⟩ | **2790** | Z | grouped products | [JSON](../schemes/balanced/8x21x28_m2790_Z.json.gz) · [TXT](../schemes/balanced/8x21x28_2790.txt.gz) · [Maple](maple/balanced/8x21x28_rank2790_tensor.mpl.gz) |
| ⟨8,21,32⟩ | **3165** | Q | grouped products | [JSON](../schemes/balanced/8x21x32_m3165_Q.json.gz) · [TXT](../schemes/balanced/8x21x32_3165.txt.gz) · [Maple](maple/balanced/8x21x32_rank3165_tensor.mpl.gz) |
| ⟨8,24,27⟩ | **3045** | Q | grouped products | [JSON](../schemes/balanced/8x24x27_m3045_Q.json.gz) · [TXT](../schemes/balanced/8x24x27_3045.txt.gz) · [Maple](maple/balanced/8x24x27_rank3045_tensor.mpl.gz) |
| ⟨8,25,27⟩ | **3201** | Q | grouped products | [JSON](../schemes/balanced/8x25x27_m3201_Q.json.gz) · [TXT](../schemes/balanced/8x25x27_3201.txt.gz) · [Maple](maple/balanced/8x25x27_rank3201_tensor.mpl.gz) |
| ⟨9,10,16⟩ | **914** | Q | grouped blocks | [JSON](../schemes/balanced/9x10x16_m914_Q.json.gz) · [TXT](../schemes/balanced/9x10x16_914.txt.gz) · [Maple](maple/balanced/9x10x16_rank914_tensor.mpl.gz) |
| ⟨9,10,27⟩ | **1467** | Q | grouped blocks | [JSON](../schemes/balanced/9x10x27_m1467_Q.json.gz) · [TXT](../schemes/balanced/9x10x27_1467.txt.gz) · [Maple](maple/balanced/9x10x27_rank1467_tensor.mpl.gz) |
| ⟨9,11,16⟩ | **981** | Q | grouped blocks | [JSON](../schemes/balanced/9x11x16_m981_Q.json.gz) · [TXT](../schemes/balanced/9x11x16_981.txt.gz) · [Maple](maple/balanced/9x11x16_rank981_tensor.mpl.gz) |
| ⟨9,11,22⟩ | **1335** | Q | grouped blocks | [JSON](../schemes/balanced/9x11x22_m1335_Q.json.gz) · [TXT](../schemes/balanced/9x11x22_1335.txt.gz) · [Maple](maple/balanced/9x11x22_rank1335_tensor.mpl.gz) |
| ⟨9,13,27⟩ | **1908** | Z | grouped blocks | [JSON](../schemes/balanced/9x13x27_m1908_Z.json.gz) · [TXT](../schemes/balanced/9x13x27_1908.txt.gz) · [Maple](maple/balanced/9x13x27_rank1908_tensor.mpl.gz) |
| ⟨9,27,29⟩ | **4004** | Q | grouped blocks | [JSON](../schemes/balanced/9x27x29_m4004_Q.json.gz) · [TXT](../schemes/balanced/9x27x29_4004.txt.gz) · [Maple](maple/balanced/9x27x29_rank4004_tensor.mpl.gz) |
| ⟨10,11,19⟩ | **1313** | Q | grouped blocks | [JSON](../schemes/balanced/10x11x19_m1313_Q.json.gz) · [TXT](../schemes/balanced/10x11x19_1313.txt.gz) · [Maple](maple/balanced/10x11x19_rank1313_tensor.mpl.gz) |
| ⟨10,12,22⟩ | **1615** | Q | grouped blocks | [JSON](../schemes/balanced/10x12x22_m1615_Q.json.gz) · [TXT](../schemes/balanced/10x12x22_1615.txt.gz) · [Maple](maple/balanced/10x12x22_rank1615_tensor.mpl.gz) |
| ⟨10,16,16⟩ | **1558** | Q | grouped blocks | [JSON](../schemes/balanced/10x16x16_m1558_Q.json.gz) · [TXT](../schemes/balanced/10x16x16_1558.txt.gz) · [Maple](maple/balanced/10x16x16_rank1558_tensor.mpl.gz) |
| ⟨10,16,24⟩ | **2280** | Q | grouped blocks | [JSON](../schemes/balanced/10x16x24_m2280_Q.json.gz) · [TXT](../schemes/balanced/10x16x24_2280.txt.gz) · [Maple](maple/balanced/10x16x24_rank2280_tensor.mpl.gz) |
| ⟨11,11,16⟩ | **1211** | Q | grouped blocks | [JSON](../schemes/balanced/11x11x16_m1211_Q.json.gz) · [TXT](../schemes/balanced/11x11x16_1211.txt.gz) · [Maple](maple/balanced/11x11x16_rank1211_tensor.mpl.gz) |
| ⟨11,11,17⟩ | **1299** | Q | grouped blocks | [JSON](../schemes/balanced/11x11x17_m1299_Q.json.gz) · [TXT](../schemes/balanced/11x11x17_1299.txt.gz) · [Maple](maple/balanced/11x11x17_rank1299_tensor.mpl.gz) |
| ⟨11,11,18⟩ | **1341** | Q | grouped blocks | [JSON](../schemes/balanced/11x11x18_m1341_Q.json.gz) · [TXT](../schemes/balanced/11x11x18_1341.txt.gz) · [Maple](maple/balanced/11x11x18_rank1341_tensor.mpl.gz) |
| ⟨11,12,17⟩ | **1360** | Q | grouped blocks | [JSON](../schemes/balanced/11x12x17_m1360_Q.json.gz) · [TXT](../schemes/balanced/11x12x17_1360.txt.gz) · [Maple](maple/balanced/11x12x17_rank1360_tensor.mpl.gz) |
| ⟨11,12,19⟩ | **1513** | Q | grouped blocks | [JSON](../schemes/balanced/11x12x19_m1513_Q.json.gz) · [TXT](../schemes/balanced/11x12x19_1513.txt.gz) · [Maple](maple/balanced/11x12x19_rank1513_tensor.mpl.gz) |
| ⟨11,13,16⟩ | **1416** | Q | grouped blocks | [JSON](../schemes/balanced/11x13x16_m1416_Q.json.gz) · [TXT](../schemes/balanced/11x13x16_1416.txt.gz) · [Maple](maple/balanced/11x13x16_rank1416_tensor.mpl.gz) |
| ⟨11,13,20⟩ | **1769** | Z | grouped blocks | [JSON](../schemes/balanced/11x13x20_m1769_Z.json.gz) · [TXT](../schemes/balanced/11x13x20_1769.txt.gz) · [Maple](maple/balanced/11x13x20_rank1769_tensor.mpl.gz) |
| ⟨11,14,17⟩ | **1627** | Q | grouped blocks | [JSON](../schemes/balanced/11x14x17_m1627_Q.json.gz) · [TXT](../schemes/balanced/11x14x17_1627.txt.gz) · [Maple](maple/balanced/11x14x17_rank1627_tensor.mpl.gz) |
| ⟨11,14,18⟩ | **1682** | Q | grouped blocks | [JSON](../schemes/balanced/11x14x18_m1682_Q.json.gz) · [TXT](../schemes/balanced/11x14x18_1682.txt.gz) · [Maple](maple/balanced/11x14x18_rank1682_tensor.mpl.gz) |
| ⟨11,14,21⟩ | **1992** | Q | grouped blocks | [JSON](../schemes/balanced/11x14x21_m1992_Q.json.gz) · [TXT](../schemes/balanced/11x14x21_1992.txt.gz) · [Maple](maple/balanced/11x14x21_rank1992_tensor.mpl.gz) |
| ⟨11,14,27⟩ | **2493** | Q | grouped blocks | [JSON](../schemes/balanced/11x14x27_m2493_Q.json.gz) · [TXT](../schemes/balanced/11x14x27_2493.txt.gz) · [Maple](maple/balanced/11x14x27_rank2493_tensor.mpl.gz) |
| ⟨11,14,28⟩ | **2597** | Q | grouped blocks | [JSON](../schemes/balanced/11x14x28_m2597_Q.json.gz) · [TXT](../schemes/balanced/11x14x28_2597.txt.gz) · [Maple](maple/balanced/11x14x28_rank2597_tensor.mpl.gz) |
| ⟨11,15,27⟩ | **2640** | Q | grouped blocks | [JSON](../schemes/balanced/11x15x27_m2640_Q.json.gz) · [TXT](../schemes/balanced/11x15x27_2640.txt.gz) · [Maple](maple/balanced/11x15x27_rank2640_tensor.mpl.gz) |
| ⟨11,16,16⟩ | **1698** | Q | grouped blocks | [JSON](../schemes/balanced/11x16x16_m1698_Q.json.gz) · [TXT](../schemes/balanced/11x16x16_1698.txt.gz) · [Maple](maple/balanced/11x16x16_rank1698_tensor.mpl.gz) |
| ⟨11,16,17⟩ | **1810** | Q | grouped blocks | [JSON](../schemes/balanced/11x16x17_m1810_Q.json.gz) · [TXT](../schemes/balanced/11x16x17_1810.txt.gz) · [Maple](maple/balanced/11x16x17_rank1810_tensor.mpl.gz) |
| ⟨11,16,19⟩ | **2013** | Q | grouped blocks | [JSON](../schemes/balanced/11x16x19_m2013_Q.json.gz) · [TXT](../schemes/balanced/11x16x19_2013.txt.gz) · [Maple](maple/balanced/11x16x19_rank2013_tensor.mpl.gz) |
| ⟨11,16,20⟩ | **2123** | Q | grouped blocks | [JSON](../schemes/balanced/11x16x20_m2123_Q.json.gz) · [TXT](../schemes/balanced/11x16x20_2123.txt.gz) · [Maple](maple/balanced/11x16x20_rank2123_tensor.mpl.gz) |
| ⟨11,16,25⟩ | **2601** | Q | grouped blocks | [JSON](../schemes/balanced/11x16x25_m2601_Q.json.gz) · [TXT](../schemes/balanced/11x16x25_2601.txt.gz) · [Maple](maple/balanced/11x16x25_rank2601_tensor.mpl.gz) |
| ⟨11,16,26⟩ | **2681** | Q | grouped blocks | [JSON](../schemes/balanced/11x16x26_m2681_Q.json.gz) · [TXT](../schemes/balanced/11x16x26_2681.txt.gz) · [Maple](maple/balanced/11x16x26_rank2681_tensor.mpl.gz) |
| ⟨11,16,29⟩ | **2975** | Q | grouped blocks | [JSON](../schemes/balanced/11x16x29_m2975_Q.json.gz) · [TXT](../schemes/balanced/11x16x29_2975.txt.gz) · [Maple](maple/balanced/11x16x29_rank2975_tensor.mpl.gz) |
| ⟨11,17,27⟩ | **3021** | Q | grouped blocks | [JSON](../schemes/balanced/11x17x27_m3021_Q.json.gz) · [TXT](../schemes/balanced/11x17x27_3021.txt.gz) · [Maple](maple/balanced/11x17x27_rank3021_tensor.mpl.gz) |
| ⟨11,17,28⟩ | **3105** | Q | grouped blocks | [JSON](../schemes/balanced/11x17x28_m3105_Q.json.gz) · [TXT](../schemes/balanced/11x17x28_3105.txt.gz) · [Maple](maple/balanced/11x17x28_rank3105_tensor.mpl.gz) |
| ⟨11,18,27⟩ | **3120** | Q | grouped blocks | [JSON](../schemes/balanced/11x18x27_m3120_Q.json.gz) · [TXT](../schemes/balanced/11x18x27_3120.txt.gz) · [Maple](maple/balanced/11x18x27_rank3120_tensor.mpl.gz) |
| ⟨11,20,22⟩ | **2879** | Q | grouped blocks | [JSON](../schemes/balanced/11x20x22_m2879_Q.json.gz) · [TXT](../schemes/balanced/11x20x22_2879.txt.gz) · [Maple](maple/balanced/11x20x22_rank2879_tensor.mpl.gz) |
| ⟨11,20,23⟩ | **3004** | Q | grouped blocks | [JSON](../schemes/balanced/11x20x23_m3004_Q.json.gz) · [TXT](../schemes/balanced/11x20x23_3004.txt.gz) · [Maple](maple/balanced/11x20x23_rank3004_tensor.mpl.gz) |
| ⟨11,20,26⟩ | **3387** | Z | grouped blocks | [JSON](../schemes/balanced/11x20x26_m3387_Z.json.gz) · [TXT](../schemes/balanced/11x20x26_3387.txt.gz) · [Maple](maple/balanced/11x20x26_rank3387_tensor.mpl.gz) |
| ⟨11,20,28⟩ | **3592** | Q | grouped blocks | [JSON](../schemes/balanced/11x20x28_m3592_Q.json.gz) · [TXT](../schemes/balanced/11x20x28_3592.txt.gz) · [Maple](maple/balanced/11x20x28_rank3592_tensor.mpl.gz) |
| ⟨11,29,32⟩ | **5868** | Q | grouped blocks | [JSON](../schemes/balanced/11x29x32_m5868_Q.json.gz) · [TXT](../schemes/balanced/11x29x32_5868.txt.gz) · [Maple](maple/balanced/11x29x32_rank5868_tensor.mpl.gz) |
| ⟨11,32,32⟩ | **6443** | Q | grouped blocks | [JSON](../schemes/balanced/11x32x32_m6443_Q.json.gz) · [TXT](../schemes/balanced/11x32x32_6443.txt.gz) · [Maple](maple/balanced/11x32x32_rank6443_tensor.mpl.gz) |
| ⟨12,12,29⟩ | **2400** | Q | grouped blocks | [JSON](../schemes/balanced/12x12x29_m2400_Q.json.gz) · [TXT](../schemes/balanced/12x12x29_2400.txt.gz) · [Maple](maple/balanced/12x12x29_rank2400_tensor.mpl.gz) |
| ⟨12,16,17⟩ | **1941** | Q | grouped blocks | [JSON](../schemes/balanced/12x16x17_m1941_Q.json.gz) · [TXT](../schemes/balanced/12x16x17_1941.txt.gz) · [Maple](maple/balanced/12x16x17_rank1941_tensor.mpl.gz) |
| ⟨13,20,22⟩ | **3382** | Z | grouped blocks | [JSON](../schemes/balanced/13x20x22_m3382_Z.json.gz) · [TXT](../schemes/balanced/13x20x22_3382.txt.gz) · [Maple](maple/balanced/13x20x22_rank3382_tensor.mpl.gz) |
| ⟨13,20,32⟩ | **4742** | Q | grouped blocks | [JSON](../schemes/balanced/13x20x32_m4742_Q.json.gz) · [TXT](../schemes/balanced/13x20x32_4742.txt.gz) · [Maple](maple/balanced/13x20x32_rank4742_tensor.mpl.gz) |
| ⟨14,17,21⟩ | **2940** | Q | grouped blocks | [JSON](../schemes/balanced/14x17x21_m2940_Q.json.gz) · [TXT](../schemes/balanced/14x17x21_2940.txt.gz) · [Maple](maple/balanced/14x17x21_rank2940_tensor.mpl.gz) |
| ⟨14,20,32⟩ | **5022** | Q | grouped blocks | [JSON](../schemes/balanced/14x20x32_m5022_Q.json.gz) · [TXT](../schemes/balanced/14x20x32_5022.txt.gz) · [Maple](maple/balanced/14x20x32_rank5022_tensor.mpl.gz) |
| ⟨15,15,22⟩ | **2885** | Q | grouped blocks | [JSON](../schemes/balanced/15x15x22_m2885_Q.json.gz) · [TXT](../schemes/balanced/15x15x22_2885.txt.gz) · [Maple](maple/balanced/15x15x22_rank2885_tensor.mpl.gz) |
| ⟨15,15,23⟩ | **2976** | Q | grouped blocks | [JSON](../schemes/balanced/15x15x23_m2976_Q.json.gz) · [TXT](../schemes/balanced/15x15x23_2976.txt.gz) · [Maple](maple/balanced/15x15x23_rank2976_tensor.mpl.gz) |
| ⟨15,17,21⟩ | **3069** | Q | grouped blocks | [JSON](../schemes/balanced/15x17x21_m3069_Q.json.gz) · [TXT](../schemes/balanced/15x17x21_3069.txt.gz) · [Maple](maple/balanced/15x17x21_rank3069_tensor.mpl.gz) |
| ⟨16,17,24⟩ | **3711** | Q | grouped blocks | [JSON](../schemes/balanced/16x17x24_m3711_Q.json.gz) · [TXT](../schemes/balanced/16x17x24_3711.txt.gz) · [Maple](maple/balanced/16x17x24_rank3711_tensor.mpl.gz) |
| ⟨16,18,23⟩ | **3750** | Q | grouped blocks | [JSON](../schemes/balanced/16x18x23_m3750_Q.json.gz) · [TXT](../schemes/balanced/16x18x23_3750.txt.gz) · [Maple](maple/balanced/16x18x23_rank3750_tensor.mpl.gz) |
| ⟨16,20,22⟩ | **4028** | Q | grouped blocks | [JSON](../schemes/balanced/16x20x22_m4028_Q.json.gz) · [TXT](../schemes/balanced/16x20x22_4028.txt.gz) · [Maple](maple/balanced/16x20x22_rank4028_tensor.mpl.gz) |
| ⟨16,23,32⟩ | **6521** | Q | grouped blocks | [JSON](../schemes/balanced/16x23x32_m6521_Q.json.gz) · [TXT](../schemes/balanced/16x23x32_6521.txt.gz) · [Maple](maple/balanced/16x23x32_rank6521_tensor.mpl.gz) |
| ⟨17,20,32⟩ | **6038** | Q | grouped blocks | [JSON](../schemes/balanced/17x20x32_m6038_Q.json.gz) · [TXT](../schemes/balanced/17x20x32_6038.txt.gz) · [Maple](maple/balanced/17x20x32_rank6038_tensor.mpl.gz) |
| ⟨17,22,32⟩ | **6598** | Q | grouped blocks | [JSON](../schemes/balanced/17x22x32_m6598_Q.json.gz) · [TXT](../schemes/balanced/17x22x32_6598.txt.gz) · [Maple](maple/balanced/17x22x32_rank6598_tensor.mpl.gz) |
| ⟨17,27,27⟩ | **6897** | Z | grouped blocks | [JSON](../schemes/balanced/17x27x27_m6897_Z.json.gz) · [TXT](../schemes/balanced/17x27x27_6897.txt.gz) · [Maple](maple/balanced/17x27x27_rank6897_tensor.mpl.gz) |
| ⟨18,22,32⟩ | **6828** | Q | grouped blocks | [JSON](../schemes/balanced/18x22x32_m6828_Q.json.gz) · [TXT](../schemes/balanced/18x22x32_6828.txt.gz) · [Maple](maple/balanced/18x22x32_rank6828_tensor.mpl.gz) |
| ⟨18,23,32⟩ | **7047** | Q | grouped blocks | [JSON](../schemes/balanced/18x23x32_m7047_Q.json.gz) · [TXT](../schemes/balanced/18x23x32_7047.txt.gz) · [Maple](maple/balanced/18x23x32_rank7047_tensor.mpl.gz) |
| ⟨19,20,28⟩ | **5761** | Q | grouped products | [JSON](../schemes/balanced/19x20x28_m5761_Q.json.gz) · [TXT](../schemes/balanced/19x20x28_5761.txt.gz) · [Maple](maple/balanced/19x20x28_rank5761_tensor.mpl.gz) |
| ⟨19,23,32⟩ | **7626** | Q | grouped blocks | [JSON](../schemes/balanced/19x23x32_m7626_Q.json.gz) · [TXT](../schemes/balanced/19x23x32_7626.txt.gz) · [Maple](maple/balanced/19x23x32_rank7626_tensor.mpl.gz) |
| ⟨19,28,32⟩ | **9246** | Q | grouped blocks | [JSON](../schemes/balanced/19x28x32_m9246_Q.json.gz) · [TXT](../schemes/balanced/19x28x32_9246.txt.gz) · [Maple](maple/balanced/19x28x32_rank9246_tensor.mpl.gz) |
| ⟨21,21,28⟩ | **6592** | Q | grouped products | [JSON](../schemes/balanced/21x21x28_m6592_Q.json.gz) · [TXT](../schemes/balanced/21x21x28_6592.txt.gz) · [Maple](maple/balanced/21x21x28_rank6592_tensor.mpl.gz) |
| ⟨23,32,32⟩ | **12294** | Q | grouped blocks | [JSON](../schemes/balanced/23x32x32_m12294_Q.json.gz) · [TXT](../schemes/balanced/23x32x32_12294.txt.gz) · [Maple](maple/balanced/23x32x32_rank12294_tensor.mpl.gz) |

## Block sums

[Construction notes](../BLOCKS.md#propagation-through-blocks)

| Format | Products | Class | Method | Coefficients |
|---|---:|---|---|---|
| ⟨3,10,16⟩ | **349** | Q | block sum | [JSON](../schemes/balanced/3x10x16_m349_Q.json.gz) · [TXT](../schemes/balanced/3x10x16_349.txt.gz) · [Maple](maple/balanced/3x10x16_rank349_tensor.mpl.gz) |
| ⟨3,11,17⟩ | **412** | Q | block sum | [JSON](../schemes/rebuilt/3x11x17_m412_Q.json.gz) · [TXT](../schemes/rebuilt/3x11x17_412.txt.gz) · [Maple](maple/rebuilt/3x11x17_rank412_tensor.mpl.gz) |
| ⟨3,13,17⟩ | **486** | Q | block sum | [JSON](../schemes/balanced/3x13x17_m486_Q.json.gz) · [TXT](../schemes/balanced/3x13x17_486.txt.gz) · [Maple](maple/balanced/3x13x17_rank486_tensor.mpl.gz) |
| ⟨3,15,17⟩ | **557** | ZT | block sum | [JSON](../schemes/balanced/3x15x17_m557_ZT.json.gz) · [TXT](../schemes/balanced/3x15x17_557.txt.gz) · [Maple](maple/balanced/3x15x17_rank557_tensor.mpl.gz) |
| ⟨3,17,17⟩ | **637** | Q | block sum | [JSON](../schemes/balanced/3x17x17_m637_Q.json.gz) · [TXT](../schemes/balanced/3x17x17_637.txt.gz) · [Maple](maple/balanced/3x17x17_rank637_tensor.mpl.gz) |
| ⟨3,17,31⟩ | **1121** | Q | block sum | [JSON](../schemes/balanced/3x17x31_m1121_Q.json.gz) · [TXT](../schemes/balanced/3x17x31_1121.txt.gz) · [Maple](maple/balanced/3x17x31_rank1121_tensor.mpl.gz) |
| ⟨3,21,25⟩ | **1127** | ZT | block sum | [JSON](../schemes/balanced/3x21x25_m1127_ZT.json.gz) · [TXT](../schemes/balanced/3x21x25_1127.txt.gz) · [Maple](maple/balanced/3x21x25_rank1127_tensor.mpl.gz) |
| ⟨3,21,26⟩ | **1168** | Q | block sum | [JSON](../schemes/balanced/3x21x26_m1168_Q.json.gz) · [TXT](../schemes/balanced/3x21x26_1168.txt.gz) · [Maple](maple/balanced/3x21x26_rank1168_tensor.mpl.gz) |
| ⟨3,21,27⟩ | **1210** | Q | block sum | [JSON](../schemes/balanced/3x21x27_m1210_Q.json.gz) · [TXT](../schemes/balanced/3x21x27_1210.txt.gz) · [Maple](maple/balanced/3x21x27_rank1210_tensor.mpl.gz) |
| ⟨3,21,31⟩ | **1381** | Q | block sum | [JSON](../schemes/balanced/3x21x31_m1381_Q.json.gz) · [TXT](../schemes/balanced/3x21x31_1381.txt.gz) · [Maple](maple/balanced/3x21x31_rank1381_tensor.mpl.gz) |
| ⟨3,25,31⟩ | **1637** | Q | block sum | [JSON](../schemes/balanced/3x25x31_m1637_Q.json.gz) · [TXT](../schemes/balanced/3x25x31_1637.txt.gz) · [Maple](maple/balanced/3x25x31_rank1637_tensor.mpl.gz) |
| ⟨3,25,32⟩ | **1684** | Q | block sum | [JSON](../schemes/balanced/3x25x32_m1684_Q.json.gz) · [TXT](../schemes/balanced/3x25x32_1684.txt.gz) · [Maple](maple/balanced/3x25x32_rank1684_tensor.mpl.gz) |
| ⟨3,28,31⟩ | **1824** | ZT | block sum | [JSON](../schemes/balanced/3x28x31_m1824_ZT.json.gz) · [TXT](../schemes/balanced/3x28x31_1824.txt.gz) · [Maple](maple/balanced/3x28x31_rank1824_tensor.mpl.gz) |
| ⟨3,29,32⟩ | **1946** | ZT | block sum | [JSON](../schemes/balanced/3x29x32_m1946_ZT.json.gz) · [TXT](../schemes/balanced/3x29x32_1946.txt.gz) · [Maple](maple/balanced/3x29x32_rank1946_tensor.mpl.gz) |
| ⟨5,14,25⟩ | **1168** | ZT | block sum | [JSON](../schemes/balanced/5x14x25_m1168_ZT.json.gz) · [TXT](../schemes/balanced/5x14x25_1168.txt.gz) · [Maple](maple/balanced/5x14x25_rank1168_tensor.mpl.gz) |
| ⟨5,17,25⟩ | **1403** | ZT | block sum | [JSON](../schemes/balanced/5x17x25_m1403_ZT.json.gz) · [TXT](../schemes/balanced/5x17x25_1403.txt.gz) · [Maple](maple/balanced/5x17x25_rank1403_tensor.mpl.gz) |
| ⟨5,21,26⟩ | **1774** | Q | block sum | [JSON](../schemes/balanced/5x21x26_m1774_Q.json.gz) · [TXT](../schemes/balanced/5x21x26_1774.txt.gz) · [Maple](maple/balanced/5x21x26_rank1774_tensor.mpl.gz) |
| ⟨9,25,29⟩ | **3732** | Q | earlier sum | [JSON](../schemes/balanced/9x25x29_m3732_Q.json.gz) · [TXT](../schemes/balanced/9x25x29_3732.txt.gz) · [Maple](maple/balanced/9x25x29_rank3732_tensor.mpl.gz) |
| ⟨12,13,26⟩ | **2372** | Q | earlier sum | [JSON](../schemes/balanced/12x13x26_m2372_Q.json.gz) · [TXT](../schemes/balanced/12x13x26_2372.txt.gz) · [Maple](maple/balanced/12x13x26_rank2372_tensor.mpl.gz) |
| ⟨12,19,28⟩ | **3644** | Q | earlier sum | [JSON](../schemes/balanced/12x19x28_m3644_Q.json.gz) · [TXT](../schemes/balanced/12x19x28_3644.txt.gz) · [Maple](maple/balanced/12x19x28_rank3644_tensor.mpl.gz) |
| ⟨12,19,29⟩ | **3746** | Q | earlier sum | [JSON](../schemes/balanced/12x19x29_m3746_Q.json.gz) · [TXT](../schemes/balanced/12x19x29_3746.txt.gz) · [Maple](maple/balanced/12x19x29_rank3746_tensor.mpl.gz) |
| ⟨13,16,26⟩ | **3177** | Q | earlier sum | [JSON](../schemes/balanced/13x16x26_m3177_Q.json.gz) · [TXT](../schemes/balanced/13x16x26_3177.txt.gz) · [Maple](maple/balanced/13x16x26_rank3177_tensor.mpl.gz) |
| ⟨14,19,27⟩ | **4139** | Q | earlier sum | [JSON](../schemes/balanced/14x19x27_m4139_Q.json.gz) · [TXT](../schemes/balanced/14x19x27_4139.txt.gz) · [Maple](maple/balanced/14x19x27_rank4139_tensor.mpl.gz) |
| ⟨16,16,27⟩ | **3926** | Q | earlier sum | [JSON](../schemes/balanced/16x16x27_m3926_Q.json.gz) · [TXT](../schemes/balanced/16x16x27_3926.txt.gz) · [Maple](maple/balanced/16x16x27_rank3926_tensor.mpl.gz) |
| ⟨16,17,27⟩ | **4195** | Q | earlier sum | [JSON](../schemes/balanced/16x17x27_m4195_Q.json.gz) · [TXT](../schemes/balanced/16x17x27_4195.txt.gz) · [Maple](maple/balanced/16x17x27_rank4195_tensor.mpl.gz) |
| ⟨16,17,28⟩ | **4326** | Q | earlier sum | [JSON](../schemes/balanced/16x17x28_m4326_Q.json.gz) · [TXT](../schemes/balanced/16x17x28_4326.txt.gz) · [Maple](maple/balanced/16x17x28_rank4326_tensor.mpl.gz) |
| ⟨16,17,29⟩ | **4487** | Q | earlier sum | [JSON](../schemes/balanced/16x17x29_m4487_Q.json.gz) · [TXT](../schemes/balanced/16x17x29_4487.txt.gz) · [Maple](maple/balanced/16x17x29_rank4487_tensor.mpl.gz) |
| ⟨19,27,27⟩ | **7616** | Q | earlier sum | [JSON](../schemes/balanced/19x27x27_m7616_Q.json.gz) · [TXT](../schemes/balanced/19x27x27_7616.txt.gz) · [Maple](maple/balanced/19x27x27_rank7616_tensor.mpl.gz) |
| ⟨21,28,31⟩ | **9732** | Q | earlier sum | [JSON](../schemes/balanced/21x28x31_m9732_Q.json.gz) · [TXT](../schemes/balanced/21x28x31_9732.txt.gz) · [Maple](maple/balanced/21x28x31_rank9732_tensor.mpl.gz) |
| ⟨21,29,31⟩ | **10078** | Q | earlier sum | [JSON](../schemes/balanced/21x29x31_m10078_Q.json.gz) · [TXT](../schemes/balanced/21x29x31_10078.txt.gz) · [Maple](maple/balanced/21x29x31_rank10078_tensor.mpl.gz) |
| ⟨22,24,31⟩ | **8499** | Q | earlier sum | [JSON](../schemes/balanced/22x24x31_m8499_Q.json.gz) · [TXT](../schemes/balanced/22x24x31_8499.txt.gz) · [Maple](maple/balanced/22x24x31_rank8499_tensor.mpl.gz) |
| ⟨22,30,31⟩ | **10833** | Q | earlier sum | [JSON](../schemes/balanced/22x30x31_m10833_Q.json.gz) · [TXT](../schemes/balanced/22x30x31_10833.txt.gz) · [Maple](maple/balanced/22x30x31_rank10833_tensor.mpl.gz) |
| ⟨24,25,32⟩ | **9641** | Q | earlier sum | [JSON](../schemes/balanced/24x25x32_m9641_Q.json.gz) · [TXT](../schemes/balanced/24x25x32_9641.txt.gz) · [Maple](maple/balanced/24x25x32_rank9641_tensor.mpl.gz) |
| ⟨24,30,31⟩ | **11468** | Q | earlier sum | [JSON](../schemes/balanced/24x30x31_m11468_Q.json.gz) · [TXT](../schemes/balanced/24x30x31_11468.txt.gz) · [Maple](maple/balanced/24x30x31_rank11468_tensor.mpl.gz) |
| ⟨24,31,31⟩ | **11913** | Q | earlier sum | [JSON](../schemes/balanced/24x31x31_m11913_Q.json.gz) · [TXT](../schemes/balanced/24x31x31_11913.txt.gz) · [Maple](maple/balanced/24x31x31_rank11913_tensor.mpl.gz) |
| ⟨25,27,32⟩ | **10744** | Q | earlier sum | [JSON](../schemes/balanced/25x27x32_m10744_Q.json.gz) · [TXT](../schemes/balanced/25x27x32_10744.txt.gz) · [Maple](maple/balanced/25x27x32_rank10744_tensor.mpl.gz) |
| ⟨25,30,32⟩ | **12222** | Q | earlier sum | [JSON](../schemes/balanced/25x30x32_m12222_Q.json.gz) · [TXT](../schemes/balanced/25x30x32_12222.txt.gz) · [Maple](maple/balanced/25x30x32_rank12222_tensor.mpl.gz) |
| ⟨25,31,32⟩ | **12674** | Q | earlier sum | [JSON](../schemes/balanced/25x31x32_m12674_Q.json.gz) · [TXT](../schemes/balanced/25x31x32_12674.txt.gz) · [Maple](maple/balanced/25x31x32_rank12674_tensor.mpl.gz) |
| ⟨26,27,32⟩ | **10971** | Q | earlier sum | [JSON](../schemes/balanced/26x27x32_m10971_Q.json.gz) · [TXT](../schemes/balanced/26x27x32_10971.txt.gz) · [Maple](maple/balanced/26x27x32_rank10971_tensor.mpl.gz) |
| ⟨26,31,32⟩ | **12972** | Q | earlier sum | [JSON](../schemes/balanced/26x31x32_m12972_Q.json.gz) · [TXT](../schemes/balanced/26x31x32_12972.txt.gz) · [Maple](maple/balanced/26x31x32_rank12972_tensor.mpl.gz) |

## Linear elimination

[Construction notes](../BLOCKS.md#reductions-by-linear-dependence)

| Format | Products | Class | Method | Coefficients |
|---|---:|---|---|---|
| ⟨3,8,17⟩ | **296** | ZT | elimination | [JSON](../schemes/variants/3x8x17_m296_ZT.json.gz) · [TXT](../schemes/variants/3x8x17_296.txt.gz) · [Maple](maple/variants/3x8x17_rank296_tensor.mpl.gz) |
| ⟨4,10,21⟩ | **570** | ZT | elimination | [JSON](../schemes/balanced/4x10x21_m570_ZT.json.gz) · [TXT](../schemes/balanced/4x10x21_570.txt.gz) · [Maple](maple/balanced/4x10x21_rank570_tensor.mpl.gz) |
| ⟨5,13,26⟩ | **1114** | ZT | elimination | [JSON](../schemes/balanced/5x13x26_m1114_ZT.json.gz) · [TXT](../schemes/balanced/5x13x26_1114.txt.gz) · [Maple](maple/balanced/5x13x26_rank1114_tensor.mpl.gz) |
| ⟨7,8,17⟩ | **616** | ZT | elimination | [JSON](../schemes/balanced/7x8x17_m616_ZT.json.gz) · [TXT](../schemes/balanced/7x8x17_616.txt.gz) · [Maple](maple/balanced/7x8x17_rank616_tensor.mpl.gz) |
| ⟨9,10,21⟩ | **1170** | ZT | elimination | [JSON](../schemes/balanced/9x10x21_m1170_ZT.json.gz) · [TXT](../schemes/balanced/9x10x21_1170.txt.gz) · [Maple](maple/balanced/9x10x21_rank1170_tensor.mpl.gz) |
| ⟨10,11,23⟩ | **1540** | ZT | elimination | [JSON](../schemes/balanced/10x11x23_m1540_ZT.json.gz) · [TXT](../schemes/balanced/10x11x23_1540.txt.gz) · [Maple](maple/balanced/10x11x23_rank1540_tensor.mpl.gz) |
| ⟨11,11,23⟩ | **1683** | ZT | elimination | [JSON](../schemes/balanced/11x11x23_m1683_ZT.json.gz) · [TXT](../schemes/balanced/11x11x23_1683.txt.gz) · [Maple](maple/balanced/11x11x23_rank1683_tensor.mpl.gz) |
| ⟨13,14,29⟩ | **3094** | ZT | elimination | [JSON](../schemes/balanced/13x14x29_m3094_ZT.json.gz) · [TXT](../schemes/balanced/13x14x29_3094.txt.gz) · [Maple](maple/balanced/13x14x29_rank3094_tensor.mpl.gz) |
| ⟨13,16,25⟩ | **3056** | Q | elimination | [JSON](../schemes/balanced/13x16x25_m3056_Q.json.gz) · [TXT](../schemes/balanced/13x16x25_3056.txt.gz) · [Maple](maple/balanced/13x16x25_rank3056_tensor.mpl.gz) |
