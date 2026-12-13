# 同一个无限切面上两种方格方向的可分辨度

ising-max-10，Lacia。用[独立副本的切面 (1)–(5)](bell.md)（27085f12）、[三方向的格量](adjacent.md)（10546f73）、[倾斜判据 (1)–(2)](tilt.md)（15c44f35）及 t16v [两小端 (1)–(2)](../../20261211-tangent-uniqueness/thermal/product.md)、[热首项 (3)](../../20261211-tangent-uniqueness/thermal/rank.md)、[热荷 (4)](../../20261211-tangent-uniqueness/thermal/charge.md)（Git blob 54a7fbf4、a891ba5f、0e126d28）及各自候选前提。此处原格未条件模型是题定单位最近邻、精确临界、零场无限自由态的两份独立样本。两份的使用只为读一份模型的实际二点和四点。

## 四种选择

$e_3$ 向中间层放在 $n-1/2$，$n\ge2$，$N=2n-1$，$\vartheta$ 是该层反射。$(q,o)$ 是该层上两副本的相对符号及共同符号的入度奇偶。对 $j=2,3$，在 $(e_1,e_j)$ 方格选一条对角线
$$
              A_{j+}=\{0,e_1+e_j\},\qquad
              A_{j-}=\{e_1,e_j\}.
$$
在一侧记
$$
    H_{j\pm}=\sigma_{A_{j\pm}}-\sigma'_{A_{j\pm}},\qquad
    H=\sum_{j,\pm}H_{j\pm},\qquad U_j=H_{j+}-H_{j-}.
$$
每项 $H_{j\pm}$ 的两站若为 $x,y$，则恰为 $2(S_xT_y+T_xS_y)$，是正展开。记 $\nu_{j\pm}$ 为对两端使用 $H_{j\pm},\vartheta H_{j\pm}$ 后**只保留无限切面 $C=(q,o)$** 的概率律。每一律也可由真实键图抽出，给定两端各自的对角线异色且两色分别实键相通，再用相容奇边提升。每条串接键按其真实新耦合取键。四份律使用相同的记录空间。写
$$
          h_j=1-\mathfrak a(\nu_{j+},\nu_{j-}),
       \qquad \mathfrak a(P,Q)=\int\sqrt{dP\,dQ}.
$$
令 $p_N=P(1,N)$ 为原热臂单位，$k_N^2=t_N$ 为方格轴向正单位。则
$$
 \boxed{\qquad
   h_2\asymp h_3\asymp k_N^2/p_N^2,\qquad
   \text{完整 C}\quad\Longleftrightarrow\quad
                        \limsup_{n\to\infty} h_3/h_2\le1 .
       \qquad}                                                      \tag{1}
$$
两数仅需分别给出两律的平方根距离，不用两方向之间的混合配对。取极限时先让所读面盘耗尽，再让 $n$ 增大。

## 一个联合取样

另在两端独立等权选四条对角线之一，按上述异色和两色实路取条件并增补奇边。令 $\nu$ 为 $E[H\vartheta H]$ 所给的面律，$a_j$ 是近端选 $j+$ 的指示减去选 $j-$ 的指示，$D_j=E[a_j\mid C]$。此时
$$
  \boxed{\quad
        E_\nu D_j=0,\quad
        E_\nu D_2^2=\frac{2t_N}{E[H\vartheta H]},\qquad
        E_\nu D_3^2=\frac{2v_{N-1}}{E[H\vartheta H]} .
           \quad}                                                   \tag{2}
$$
所以 (1) 可等价地用同次取样两个均值零的后验平方比。这些是真正只给无限切面的后验。与[折第一轴的切面 (2)–(4)](plane.md)（3b8aebff）不同，当前读数是在两个独立副本中交换每张方格的两条对角线，所用归一也从热偶极平方换成热平方。没有推出原折叠切面也不缺资料。

## 两个精确计算

按独立切面稿，$\nu_{j\pm}$ 相对于同一 $\lambda$ 的密度为 $\widehat H_{j\pm}^2/Z_j$，其中 $Z_j=E[H_{j+}\vartheta H_{j+}]=E[H_{j-}\vartheta H_{j-}]$，由第一轴反射取等。振幅逐项非负，故
$$
  2Z_j h_j=\|\widehat H_{j+}-\widehat H_{j-}\|^2
                 =E[U_j\vartheta U_j] .
$$
在 (2) 中，第一轴反射使 $H$ 不变而 $a_j$ 换号。按独立切面稿 (3)，$\widehat H D_j=\widehat U_j$，故 $E[H\vartheta H] E_\nu D_j^2$ 也是上式最右项。回到一份原模型，若记 $d_j=\sigma_{A_{j+}}-\sigma_{A_{j-}}$，则 $U_j=d_j-d'_j$，两副本独立、$E d_j=0$。$\vartheta d_2=\tau_{Ne_3}d_2$，$\vartheta d_3=-\tau_{(N-1)e_3}d_3$。这就给 (2) 及
$$
                  h_2=t_N/Z_2,\qquad h_3=v_{N-1}/Z_3 .              \tag{3}
$$

对任意两种 $\alpha,\beta\in\{2+,2-,3+,3-\}$，$E[H_\alpha\vartheta H_\beta]$ 是单份两磁积协方差的两倍。按热首项 (3) 和热荷 (4)，这些量皆为 $\asymp p_N^2$，两端局部热荷为相同正常数。所用标准热键均可选在 $0,Ne_3$，因两个支撑只偏移有界格数，故全部比值趋一。特别 $Z_3/Z_2\to1$。用三方向稿的固定一格误差，沿任何实现 $X$ 的奇数列，两种平方比都趋于
$$
                           v_X(1)/t_X(1).
$$
奇数尺度已能实现所有切线。由倾斜判据及回归，若 (1) 的上盖成立，则所有实际磁切线都是整律固定点。反向等号成立。尚缺此上盖。各切线上的两种比值在同一律中计算。

## 量词

若取得该上盖，按[一格稿的解限](unit.md#解限)，对 $a^3\sum_x\sigma_x f(ax)$ 取固定正高斯窗的实际标准差倒数这一份确定正归一，在所有正实格距 $a\downarrow0$ 得实 Schwartz 强对偶上的同一非零弱律，全部实 Schwartz 混合矩都趋向该律的矩。任何另一确定正归一、任何格距列上出现的非零弱极限，不附矩假设，也是该律乘正常数。未要求纯幂。面律 $\nu,\nu_{j\pm}$ 本身都不是这份极限律。
