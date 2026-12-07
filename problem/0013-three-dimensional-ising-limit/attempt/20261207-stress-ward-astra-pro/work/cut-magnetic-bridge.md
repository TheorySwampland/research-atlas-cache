# 完整切口行电流的磁性桥公式

对两个非负磁源，整个切面上的有向行电流可以在它们原有的两点函数权下取一次期望。每幅图只有分开两枚磁源的桥能贡献，沿两源之间的先后次序，其权从两端按几何级数衰减。因而截去中段的逐图误差与切面面积无关。

## 用原两点函数归一化

沿用[切口双臂公式 (1)–(3)](cut-current-pairing.md)的半图 $H$、切面 $\Gamma$ 和同一切口两侧的转移坐标。先取时间端自由、关于切口对称的有限圆柱。上源折回下半图，记两个端点为 $y,z$，均在 $H\setminus\Gamma$。设 $\beta=\beta_c$，$t=\tanh\beta$，$\rho=(1-t)/(1+t)=e^{-2\beta}$。对非负整数边流 $m$，写 $D$ 为其正重数边支撑图的分量，计入孤点，
$$
 d(D)=|D\cap\Gamma|,\qquad
 w(m)=2^{\sum_e m_e-|V(H)|+k(m)}\prod_e\frac{\beta^{m_e}}{m_e!},
$$
其中 $k(m)$ 为分量数。再记 $E_h=((1+t)^h+(1-t)^h)/2$、$O_h=((1+t)^h-(1-t)^h)/2$。原两点函数为 $K(y,z)=\langle\Phi_y,\Phi_z\rangle$，其第二枚自旋在物理上位于上半图。令 $M$ 为含 $y,z$ 的磁性分量。若 $y\ne z$，源集 $\partial m=\{y,z\}$ 的分量奇偶性保证这样的 $M$ 存在；若 $y=z$，取含该点的分量。则
$$
 K(y,z)=\sum_{\partial m=\{y\}\triangle\{z\}}
 \frac{w(m)}{\mathcal Z}\,O_{d(M)}\prod_{D\ne M}E_{d(D)}.              \tag{1}
$$
事实上，在同一切口占据集 $B\subset\Gamma$ 上，两色电流的源分别是 $B\triangle\{y\}$、$B\triangle\{z\}$。第一色源在各分量数目须为偶；于是 $B$ 在 $M$ 内取奇数点，在其余分量取偶数点。可行着色数已计在 $w$ 中，求和 $t^{|B|}$ 即给 (1)。正权图必有 $d(M)\ge1$。以 (1) 的各项除以 $K(y,z)>0$ 得到概率律 $\mathbb P_{y,z}$。

## 从有向双臂到一条桥

将切面上的 $e_1$ 边都定向为 $u\to v=u+e_1$。若删除一条边的**全部副本**后 $y,z$ 不再相连，称其为磁性桥。记 $d_y(e),d_z(e)$ 为删除该边后分别含 $y,z$ 的两个分量的切面顶点数，$d_y+d_z=d(M)$。令 $s_e=+1$ 表示从 $y$ 侧到 $z$ 侧经过 $u\to v$，反向记为 $-1$。对 $y=z$ 取桥集为空。设
$$
 S(m;y,z)=\frac12
  \sum_{\substack{e\subset\Gamma,\ e\parallel e_1\\ e\ \text{为磁性桥}}}
  s_e\,\frac{\rho^{d_y(e)}+\rho^{d_z(e)}}{1-\rho^{d(M)}} .
$$
则整个切面有精确等式
$$
             \langle\Phi_y,J_1\Phi_z\rangle
                    =K(y,z)\,\mathbb E_{y,z}S(m;y,z).                 \tag{2}
$$

证明时固定切面边 $e=(u,v)$。双臂公式中，含 $u,v$ 的两个分量 $P,Q$ 必须不同，各含一枚磁源；否则贡献为零。旧图 $n$ 的该边重数为零。添入任意正奇数 $k$ 条该边，把 $P,Q$ 连成 $M$，总源变为 $\{y\}\triangle\{z\}$。反过来，对右边的任一磁性桥，跨删除所得割集的电流奇偶性要求 $k=m_e$ 为奇数，删去全部副本即回到旧图。除 $P,Q$ 外，各未变分量的因子在比值中约去。分量数减少一，因此
$$
 \sum_{k\ge1,\ k\ {\rm odd}}\frac{w(n+k\mathbf1_e)}{w(n)}
       =\sum_{k\ {\rm odd}}2^{k-1}\frac{\beta^k}{k!}
       =\frac{\sinh(2\beta)}2.
$$
令 $p=d(P)-1,\ h=d(Q)-1$，切面标记边的两端各扣去一次。在旧图中，两种切口交换的净因子为
$s_e(t/2)(E_p E_h-O_p O_h)$。在新图中，相应因子为
$[\sinh(2\beta)/2]O_{p+h+2}$。取比给
$$
 s_e\frac{t}{\sinh(2\beta)(1+t)^2}
       \frac{\rho^p+\rho^h}{1-\rho^{p+h+2}}
   =\frac{s_e}{2}\frac{\rho^{p+1}+\rho^{h+1}}{1-\rho^{p+h+2}} .
$$
新图上的桥系数只依赖删除后两臂的顶点数，与 $k$ 无关，故可逐边加回到原概率律 (1)。正号对应 $y\in P,z\in Q$，与占据基中 $\langle Cu|J_{1,e}|Cv\rangle=+1/2$ 一致。

## 不依赖面积的两端截断

将 $M$ 中所有非桥边收缩成分块，分块之间的桥构成一棵树。磁性桥恰落在 $y$ 块到 $z$ 块的唯一路径上。按这条路的次序，切面切向桥的 $d_y$ 严格递增，因为后一桥的 $y$ 侧包含前一桥的整个 $y$ 侧和其对端切面顶点。因此每个 $d_y=1,\ldots,d(M)-1$ 至多出现一次。记 $S_{<d}$ 只保留 $\min(d_y,d_z)<d$ 的桥。对整数 $d\ge1$，若 $b=d(M)\ge2d$，被删项绝对值之和至多
$$
 \frac{1}{2(1-\rho^b)}\sum_{h=d}^{b-d}(\rho^h+\rho^{b-h})
 =\frac{\rho^d-\rho^{b-d+1}}{(1-\rho)(1-\rho^b)}
 \le\frac{\rho^d}{1-\rho}.                                          \tag{3}
$$
若 $b<2d$，被删项为空。特别地 $|S|\le\rho/(1-\rho)$；同一界还控制全部桥项绝对值之和。

在[固定正磁源](flat-flux-calibration.md)上，以
$A_R^{-2}f(y/R)g^\theta(z/R) K(y,z)/K_{f,g}$ 混合端点律，其中 $K_{f,g}=\langle\Phi_f,\Phi_{g^\theta}\rangle=\langle F_f F_g\rangle$ 是这对物理磁源的原二点读数，$g^\theta$ 表示上源折回后的格点权。于是完整原生通量是 $-rR K_{f,g}\,\mathbb E S$，截断的绝对误差至多
$$
             \frac{rR\rho^d}{1-\rho}\,\langle F_f F_g\rangle .         \tag{4}
$$
对有符号测试，(4) 的上界改用 $\langle F_{|f|}F_{|g|}\rangle$。特别有 $|\langle\Phi_f,J_1\Phi_{g^\theta}\rangle|\le[\rho/(1-\rho)]\langle F_{|f|}F_{|g|}\rangle$。所有式子均保留磁源的原归一化。对上述固定光滑探针，无限格上 $K_{f,g}=O(1)$，因为每个源点到另一测试支撑的两点函数和至多 $C\chi_{C R}\le C'\chi_R$，而 $A_R^2=R^3\chi_R$。对每个 $R$ 可沿[矩形耗尽](flat-flux-exhaustion.md)选有限图，使 $K_{f,g}$ 及完整平面读数各逼近无限格至 $1/R$；自由时间端可最后在每个所选横截面上取得充分远。取 $d=\lceil(2\beta_c)^{-1}(1+\epsilon)\log R\rceil$，$\epsilon>0$，(4) 为 $O(R^{-\epsilon})$。无需给无限图的单个桥事件指定概率极限。

对所用的正磁源，折回以后有 $g^\theta(z/R)=f((z-me_1)/R)$，$m=3R/2$，且 $f$ 关于第一坐标原点偶对称。切面中垂反射 $L(x)_1=m-x_1$，保持另外两坐标。在 $e_1$ 周期横截面上，它保持图、自旋权和时间端。变换 $(m_{\rm graph},y,z)\mapsto(Lm_{\rm graph},Lz,Ly)$ 保持上述混合律，交换 $d_y,d_z$。反射倒转正向切面键，而交换磁端也倒转路径，两次反转使 $s_e$ 不变。因此 (2) 中两端的带符号平均相等，(3) 的对称截断后也相等。匹配仍要求带符号的早期桥给出定量偏差：若 $\mathcal C_R$ 为同一对磁源的接触，必须有 $r R K_{f,g}\,\mathbb E S_{<d}=\mathcal C_R+o(1)$。每条桥的系数及热力学截断均已确定，桥的朝向平均尚待估计。
