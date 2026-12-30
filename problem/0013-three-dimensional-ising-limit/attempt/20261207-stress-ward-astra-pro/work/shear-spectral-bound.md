# 原单位剪切的静态易感率与低能谱矩

取平移方向 $q=e_1$、切口法向 $n=e_3$，原切面中出现的单个面对角键差为
$$
 P_x=\sigma_x\sigma_{x+q+n}-\sigma_{x+q}\sigma_{x+n}.
$$
其均值由反射为零。在精确临界三维最近邻无限自由态中，面元自相关满足
$$
 \sum_{x\in\mathbb Z^3}|\langle P_0P_x\rangle|<\infty,\qquad
 \sum_{m=2}^{\infty}m^2|\langle P_0P_{me_i}\rangle|<\infty
 \quad(i=1,2,3).                                                     \tag{1}
$$
特别地，三个方向均有 $\langle P_0P_{me_i}\rangle=o(m^{-3})$。整格坐标和使用原单位面元，包含原平面通量中的全部自旋配对。以下不需要关于磁化率是否为 $o(R^2)$ 的输入。

## 相邻两层的二点函数差

暂以 $e$ 表示某个坐标法向，在平行于镜面的二维格上置
$$
 d(a,b)=G(a,b,0)-G(a,b,1),\qquad d_m=d(m,0).
$$
右端坐标的最后一维为 $e$。过键镜折叠给 $d\ge0$。另外
$$
 \sum_{a,b}d(a,b)\le C,\qquad \sum_{m\ge1}m\,d_m<\infty.             \tag{2}
$$
第一式可直接在偶周期立方环面上证明。先沿两个切向坐标求和，得到 $L^{-1}\sum_p(1-\cos p)\widehat G_L(0,0,p)$。零模的乘子严格消失，非零模的最近邻红外上界为 $[2\beta_c(1-\cos p)]^{-1}$。逐项的非负性、临界态唯一性及 Fatou 引理给无限格结果。[完整切面位移尾和 (4)](flat-displacement-order.md) · [红外界](https://arxiv.org/html/1912.07973v4#S5.SS2)

第二式需要处理两维和中的坐标轴。对切向坐标反射及平面 $a-b=k$ 的反射 $\psi$，若源的切向投影 $0$ 与 $v$ 在同侧，则 $d(v)\ge d(\psi v)$。实际差是两磁腿都对 $e$ 镜和 $\psi$ 取奇投影所得的二点矩的正倍数。两镜对易，各轨道作四字符分解，在双奇字符上同时变换两端的符号。给定轨道振幅，剩下的字符矩有非负高温展开。$\psi$ 取穿格点的对角镜时，墙上只保留对它为偶的字符，最近邻键不能越过该墙。另一张过键镜上的自镜像边只给依赖振幅的权。故上述正性也适用于这种混合镜面。推导可先在兼容两镜的有限自由域进行。例如把逐渐增大的立方盒取关于有限反射群的轨道并取诱导图，再作自由耗尽。[四色展开的符号检验](compact-shear-bridge.md) · [对角镜上的字符退化](https://github.com/TheorySwampland/ising-model-cache/blob/75cfc004bf4c6aa7ad45358372c31f7470cd65ed/research/critical-3d-ising-stress-scale-path/work/shear-threshold.md)

坐标镜给 $d(a,b)$ 在非负象限逐坐标非增。在 $a-b=\lfloor m/2\rfloor$ 上比较 $(m,0)$ 与 $(\lfloor m/2\rfloor,\lceil m/2\rceil)$，得到 $d_m\le d(\lfloor m/2\rfloor,\lceil m/2\rceil)$。取 $m=2^j$，正方块 $m/4\le a,b<m/2$ 的质量至少为 $c m^2 d_m$。这些二倍方块互不相交，故 $\sum_j 2^{2j}d_{2^j}<\infty$。由 $d_m$ 非增即得 (2) 及 $d_m=o(m^{-2})$。

## 在一个共同镜面上折叠两个剪切

令第二个面元相对第一个面元沿坐标轴 $e_i$ 平移 $m$ 格。在 $\{q,n\}$ 中选垂直于 $e_i$ 的一轴作折叠法向 $e$。两面元同时跨过同一张过键镜。在正半空间的边界层，以 $r,s$ 表示面元内切向相邻两点，以 $D_r=(\sigma_r-\sigma_{\theta r})/2$、$S_r=(\sigma_r+\sigma_{\theta r})/2$ 表示差、和自旋。于是按面元方向，有 $P=\pm2(D_rS_s-S_rD_s)$，两个面元用同一方向。

给定异号域 $J$，$D$ 与 $S$ 分属条件独立的两个零场铁磁模型。$D$ 的条件二点矩随 $J$ 递增，$S$ 的随之递减。$J$ 的 FKG 因此把展开后的每项上盖为这两个边缘的二点函数之积。过键镜的边界权 $\exp(-2\beta_c|J\cap\Gamma|)$ 为逐站因子，保持该 FKG。不活跃点的自旋变量在相应子图中取零。[法向折叠与 FKG (4a)](cut-current-pairing.md)

在所选边界层上，两条边缘线各自精确为 $d(v)/2$ 与 $[G(v,0)+G(v,1)]/2$，各位移 $v$ 是 $m e_i$ 的有界切向偏移。以 (2) 中的坐标单调性、立方对称及原磁二点上界 $G(z)\le C/(1+|z|_\infty)$，得到
$$
 |\langle P_0P_{me_i}\rangle|\le \frac{C}{m}d_{m-1}
          \qquad(m\ge2).                                              \tag{3}
$$
这一步的两个磁端都是第二个实际面元中的格点。一条磁腿同时在两个端点取邻层差。

## 从三个转移方向得到整格界

沿任意坐标 $e_i$ 的原层转移（除去 Perron 根）是正自伴收缩 $T_i$。若 $e_i$ 垂直于面元，则 $P$ 位于一层，存在 $\psi_i=P\Omega$ 使轴向矩为 $\langle\psi_i,T_i^m\psi_i\rangle$。若 $e_i$ 是面元内的一轴，则 $P$ 在两个相邻层之间。把原层转移核逐元乘以 $P(s,t)$ 所得的插入记作 $K_P$，这里 $P(t,s)=-P(s,t)$，故 $K_P^*=-K_P$。此时以 $\psi_i=K_P\Omega$，$m\ge1$ 的轴向矩为 $-\langle\psi_i,T_i^{m-1}\psi_i\rangle$。两种公式先在有限横截面、无限长的柱中成立，横截面局部耗尽即得原临界自由态。

任一额外的切向格移在两向量之间插入与 $T_i$ 对易的幺正。因此由 Cauchy–Schwarz，对 $|v_i|=m$ 均有 $|\langle P_0P_v\rangle|\le|\langle P_0P_{me_i}\rangle|$。可在周期横截面先作这一比较。立方壳 $|v|_\infty=m$ 有 $O(m^2)$ 个格点。以最大位移所在的轴作转移，(2)–(3) 遂给 (1)。

令 $\mu_i$ 为 $\psi_i$ 在 $E=-\log T_i$ 上的正谱测度。按轴有 $a_i=0$ 或 $1$，其 Laplace 矩等于 $|\langle P_0P_{me_i}\rangle|=\int e^{-(m-a_i)E}\,d\mu_i(E)$。将 (1) 的 $m^2$ 权求和，对 $0<E\le1$ 用 $\sum_{m\ge2}m^2e^{-(m-a_i)E}\asymp E^{-3}$ 得
$$
 \mu_i(\{0\})=0,\qquad
 \int_{(0,1]} E^{-3}\,d\mu_i(E)<\infty,\qquad
 \mu_i([0,\epsilon])=o(\epsilon^3).                                 \tag{4}
$$
这收紧了剩余第三轴上已有的 $O(\epsilon^2)$ 上界，同时适用原切面的法向转移。[同一剪切的二磁谱阈值](https://github.com/TheorySwampland/ising-model-cache/blob/75cfc004bf4c6aa7ad45358372c31f7470cd65ed/research/critical-3d-ising-stress-scale-path/work/shear-threshold.md)

## 有限且非零的原剪切易感率

记 $\Xi_P=\sum_v\langle P_0P_v\rangle$，它由 (1) 绝对收敛。取大立方格盒 $\Lambda$，$B_\Lambda=\sum_{x\in\Lambda}P_x$。平移不变性与绝对可和性给 $\operatorname{Var}(B_\Lambda)/|\Lambda|\to\Xi_P$。这个极限严格正。选取盒内部的 $4\mathbb Z^3$ 子格 $U$，保留一个固定宽度的边缘。给定 $\sigma_{U^c}$，$U$ 中的自旋在原模型中独立，条件方差均至少为 $\operatorname{sech}^2(6\beta_c)$。每枚 $\sigma_u$ 在 $B_\Lambda$ 中的系数为
$$
 h_u=\sigma_{u+q+n}+\sigma_{u-q-n}-\sigma_{u+q-n}-\sigma_{u-q+n}.
$$
没有二次项同时含 $U$ 中两点。四个系数自旋有一个固定赋值使 $h_u=4$。局部有限能给这一赋值与盒长无关的正概率下界。于是 $\mathbb E\operatorname{Var}(B_\Lambda\mid\sigma_{U^c})\ge c|U|$，证明 $0<\Xi_P<\infty$。对任意两个紧支光滑标量权 $\varphi,\zeta$，同一绝对求和给出接触二点极限
$$
 R^{-3}\sum_{x,y}\varphi(x/R)\zeta(y/R)\langle P_xP_y\rangle
             \longrightarrow \Xi_P\int \varphi(z)\zeta(z)\,dz.       \tag{5}
$$

还可直接取原切面的零切向动量。在切面正方块 $A$ 上取 $|A|^{-1/2}\sum_{u\in A}K_{P_u}\Omega$，其谱矩为两个归一方块的相互作用。由 (1)，在每个法向间距 $m\ge1$ 先取方块耗尽，得到
$$
 -\sum_{u\in\Pi}\langle P_0P_{u+mn}\rangle
                  =\int e^{-(m-1)E}\,d\mu_\Pi(E).
$$
方块向量的范数平方正是 $m=1$ 的矩，故一致有界。谱测度可先在紧区间 $e^{-E}\in[0,1]$ 弱收敛，再由全部矩唯一确定。左侧非负且对 $m$ 可和，所以无零能原子，而且 $\int_{(0,1]}E^{-1}\,d\mu_\Pi(E)<\infty$。这里的面元就是原 Ward 面上求和的那一个。

原平移检验中的两枚磁窗位于切面两侧，由它们分别制备的是自旋翻转奇态 $\Phi_f,\Phi_g$。式 (4) 控制 $K_P\Omega$ 的低能权重。Ward 匹配还需要 $K_P$ 在这两个奇态之间的带符号矩阵元，沿整张切面求和并乘 $R$。要证明四次、六次体项的总余项为 $o(1)$，仍须确定这一奇态矩阵元的系数。[原两磁源的谱公式 (2)](flat-flux-calibration.md)
