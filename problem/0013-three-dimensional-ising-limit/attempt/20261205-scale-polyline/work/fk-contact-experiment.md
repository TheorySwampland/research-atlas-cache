# 逐层接合的细线，在自由盒和 torus 上能留下多少信号

在 \(L^3\) 上划 \(4^3\) 个小块。每个小块先启用穿过中心的纵向细线。沿线探查块内的物理开簇，记录其窗质量、连通性和大小。合并八个子块时，如果至少四个子块的已探簇达到阈值，便在这份母块作用上启用三条中心轴线。给母块再做相同的检测，然后才合成整个盒。各份报告始终使用这份构形已经接到的子块，最后令所有未探簇上的站自旋各自独立。

子块边长为 \(b\) 时，阈值预设为 \(0.5\,U_L(b/L)^{9/4}\)，\(U_L\) 是先前独立自由盒链给出的原总磁化标准差。幂 \(9/4\) 来自旧 \(3/2\) 分支的总磁化单位，作为选择相互作用的依据。两个边界使用同一规则。抽样时按子块、母块、根的顺序接入实际 FK 边，torus 的外侧周期接边在根接入。探查只沿已启动的分量进行。粗块需保留边界分划、待用的祖先种子终端及相应质量。一个已经从当前边界闭合的簇若仍含潜在祖先种子，仍留两种最终着色权重。程序用并查集直接采这份完整记录。种子站合计 \(O(L)\)，其触及的原簇可以伸到整个盒中。[两层选择和精确簇着色](../script/wick-path-free.cpp) · [严格的原四窗回传](fk-contact-return.md)

## 原来的四个分离窗

四个原磁窗的中心是 \(L/4+(L/2)c\)，\(c\) 依次为 \(000,011,101,110\)，使用仓内原积型光滑窗。单位是四个原单窗方差均值的平方。整盒响应 \(r_I(2)\) 另以同一边界下原整盒磁化的标准差定单位。表中 \(w_L\) 是修改端本身，响应栏是严格比较式给原模型的上界的抽样估计。

| \(L\) | 自由盒 \(w_L\) | torus \(w_L\) | 自由盒 \(r_I(2)\) 上界估计 | torus \(r_I(2)\) 上界估计 |
| ---: | ---: | ---: | ---: | ---: |
| 16 | \(0.001202\pm0.000134\) | \(0.2926\pm0.0061\) | \(0.8559\pm0.0019\) | \(0.5857\pm0.0011\) |
| 32 | \(0.001249\pm0.000162\) | \(0.2860\pm0.0113\) | \(0.8670\pm0.0069\) | \(0.5841\pm0.0022\) |
| 64 | \(0.000795\pm0.000330\) | \(0.2876\pm0.0061\) | \(0.8644\pm0.0069\) | \(0.5898\pm0.0026\) |
| 128 | \(0.000667\pm0.000349\) | \(0.2874\pm0.0133\) | \(0.8716\pm0.0104\) | \(0.5973\pm0.0011\) |

周期盒的四窗较强。旧的有限体积至无限格证明用自由盒。自由 \(128^3\) 的四窗读数离零约 1.9 个标准误，与前几档一起看，固定下界仍需解析输入。整盒在这四个尺寸的响应差容易分辨。\(128^3\) 自由盒中，中层的启动率为 0.505，根为 0.811。周期盒分别为 0.691、0.969。[逐层整盒数据](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-magnetic-block-path/fk-contact-hierarchy-result.json) · [四窗数据与同链配对差](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-magnetic-block-path/fk-contact-window-result.json)

在自由 \(128^3\)，仅用起始细线时原 \(r_I(2)\) 的上界估为 0.87259，按子块实际状态启动母线后为 0.87158。相同两种规则下四窗 \(w_L\) 的配对变化为 \((-1.40\pm2.20)\,10^{-7}\)。这个试验里，起始线网已经保住几乎全部看得见的四窗信号，后两层的调节对它的额外增益很小。四窗公式中的单簇正项 \(2E Q/V^2\) 估为 0.002530，三项配对协方差总和为 0.001862。样本中把 \(Q\) 换成贡献最大的一枚簇，其四窗差额在报告精度内相同。对读数较清楚的整盒，另有只检查前 33 枚簇的严格判据。[固定的 33 簇判据](fk-contact-rank.md)

## 两种对照

另在独立自由链上固定几何，不作反馈。\(L=128\) 时，只从一条中心线出发得到原 \(r_I(2)\) 上界 \(1.0601\pm0.0201\)，一张中面给 \(0.9188\pm0.0159\)，七个坐标面位置两两相交得到的 147 条线给 \(0.8745\pm0.0134\)。用单条线为起点，仅在它碰到一枚质量超过半个原单位的大簇时才启动整张线网，所得为 \(1.1711\pm0.0342\)。这条选择把高质量构形集中在已启动的一侧，簇质量二次和的波动足以吃掉四阶收益。对实测为正的 147 线图，只保留原单位下最大一枚已探簇的四次质量给正项，减去已探质量二次和的全部方差费用，仍给原负四阶下界 \(0.1706\pm0.0302\)。[同一构形的几何对照和费用](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-magnetic-block-path/fk-contact-return-result.json)

让各站独立带 Poisson 种子，固定打点率 \(t\) 后各簇的种子响应与符号均可精确求和。只给已探簇施场时，\(L=128,\ t=2,8,16\) 的修改端负四阶依次为 \(-0.1210\pm0.0191,\ 0.1729\pm0.0281,\ 0.2192\pm0.0282\)。采用匹配余图二点的高斯模型后，有全尺寸的单侧误差 \(8/(e^2t^2)\)。即使在没有解析求出余图二点时，上述已探簇读数也给这个端点的负四阶下界。[均匀费用的推导](fk-contact-return.md)

## 复算

全部尺寸用 \(\beta=0.221654626\)，每项每尺寸、每边界独立四链，各丢弃前 1024 次更新，保留 8192 次，\(L=128\) 保留 2048 次。误差是删除整条独立链的一倍标准误，重新计算原方差单位。窗口与整盒使用不同种子。两个修改模型在同一构形上的差使用配对误差。六站图直接枚举核对了 1260 项混合四阶比较与 450 次逐站耦合恢复。在零键与完全对齐极限，两种边界都重现精确四窗读数。原有树记录、总磁化、末格条件均值与簇翻号四种采样模式亦作了逐字节回归核查。

~~~sh
uv run script/fk-contact-sample.py --modes fixed
uv run script/fk-contact-sample.py --modes hierarchy-free hierarchy-torus
uv run script/fk-contact-sample.py --modes window-free window-torus
uv run script/fk-contact-check.py
uv run script/fk-contact-return.py
uv run script/fk-contact-return.py --modes hierarchy-free hierarchy-torus --output output/fk-contact-hierarchy-result.json
uv run script/fk-contact-windows.py
uv run script/fk-contact-rank.py
uv run script/fk-contact-rank.py --sample hierarchy-free --output output/fk-contact-rank-confirm-result.json
uv run script/fk-contact-frozen.py
~~~
