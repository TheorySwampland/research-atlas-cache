# 平面白噪声报告的完整密度

固定最近邻临界零场自由态。采用[全尺度界][power]与[严格上幂][upper]，记 $g_l^2=G(\lfloor l\rfloor e_1)$，$g_l=1$ 于 $0\le l<1$，取 $1<p=2b<3/2$ 使
$$
             g_r/g_s\le C(s/r)^b\qquad(1\le r\le s).
$$
取固定有界平面矩形上的 Lebesgue 测度 $\omega$，也允许任意紧支有限非负测度，满足
$$
              \omega(B_l(x))\le C l^d,\qquad 4p/3<d\le2 .
                                                                    \tag{1}
$$
若要用[留隙平面](dust.md)，可让 Cantor 比例足够接近 $1/2$ 使之满足 (1)。该稿本身只须 $d>p$。

在 $L^2(\omega)$ 上写 $S(x)=\sqrt t\,u_R\sigma_{\lfloor R x\rfloor}$，$u_R\asymp 1/g_R$ 为题面方差一规范的密度因子，$t>0$ 固定。$Y=S+W$，$W$ 为标准白噪声。令 $K=E S\otimes S$，$H=I+K$，$P$ 为 $Y$ 的律，$\Gamma=N(0,H)$。在有限格胞的归一指标上计算即可。$S_i^2$ 逐坐标确定，可将每个格胞再任意细分，补入无信号的正交补。记 $\gamma$ 为标准白噪声律，$L$ 是 $H^{-1/2}Y$ 的律相对 $\gamma$ 的密度。

**结论。** 沿任一实际场收敛列，$L$ 及其倒数在[三维密度稿 (1)][density]的全部意义下强收敛到相应面迹的量，含两个方向的相对熵。对边界相接的两张平面矩形，全部带噪读数之间的互信息也有有限极限。这里的估计在 $R$ 上一致，但没给出两条不同收敛列的同一极限。

三维论证所需的 $\operatorname{tr}K^3$ 在 (1) 的范围内不必一致有界。改用任意实背景下的四阶累积量和 $\operatorname{tr}K^4$。

## 四个有实场的标记

在任意实外场下取四枚原格点 $x_1,\dots,x_4$，允许重复。以最大范数的格距和一取大，在四标签的完全图中选一棵最小生成树，边长从小到大为 $r,s,l$。则
$$
      \boxed{\quad
      |\kappa_4(\sigma_{x_1},\dots,\sigma_{x_4})|
                     \le C(g_r g_s g_l)^{4/3}.
      \quad}                                                        \tag{2}
$$
只需完整全格，场可限于有限支撑，常数与强度和符号无关。

写 $d_i$ 为第 $i$ 点到最近其它标记的距离（至少一）。若 $d_i$ 大，在它周围取半宽 $\lfloor d_i/10\rfloor$ 的小盒，给出所有小盒外资料。对很近的点直接读原自旋。用 $Z_i$ 表这些条件均值扣去原实场均值。小盒彼此分离，故所有多线性矩均可改用这些条件均值，直接读出的重复标记不受影响。由边界单调性、[Ding–Song–Sun][dss] 去除共同场及[正臂][power]，
$$
        |Z_i|\le Cg_{d_i},\qquad
        0\le E Z_i Z_j\le C g_{|x_i-x_j|}^2 \quad(i\ne j).
$$
各 $Z_i$ 都是外部自旋的递增函数。对四标签的任意非平凡二分 $I,J$，有
$$
 |\kappa_4|\le C\sum_{i\in I,\,j\in J}
                     g_{|x_i-x_j|}^2
                      \prod_{k\notin\{i,j\}}g_{d_k}.               \tag{3}
$$
确实对两组内的乘积应用 FKG 的 Lipschitz 协方差上盖。将每组的乘积分别从一份正线性和中加、减，两种符号都递增，线性和中各系数就是该坐标的 Lipschitz 界，将相应协方差相加即可。若分成二加二，该组内配对恰被扣掉。若分成一加三，单点已中心化。其余配对至少有一条跨边，另一条用上确界。

去掉树的最长边后两组之间的距离至少 $l$。若为二加二，各自内部边长为 $r,s$，(3) 给 $C g_l^2g_rg_s$，已足够。若为一加三，三点组的两边为 $r,s$，(3) 给 $C g_l^2g_r^2$。再把最近的一对与另两点分开，跨距至少 $s$，(3) 给 $C g_s^2 g_r g_l$。前界取 $1/3$ 次，后界取 $2/3$ 次，得 (2)。树的切分性质来自换掉一条较长边可降低树长；有平手也无妨。

记 $T_4(y)$ 为后验四阶累积量张量，归一指标的各项都含相应格胞质量平方根。由 (2)，
$$
 \sup_y\|T_4(y)\|_{\rm HS}^2\le C_t,\qquad
 \sup_y \sum_{i\in I,j,k,m}|(T_4)_{ijkm}(y)|^2\le C_t\,\omega(I).    \tag{4}
$$
任意两枚指定槽距离小于 $\delta$ 的平方质量上极限至多 $C_t\delta^{d-4p/3}$。具体地，固定一槽为根，选树仅有限种。每边在物理尺度 $a$ 的二幂带至多花 $C_t a^{d-4p/3}$，把最细一格当作 $1/R$。从根向叶分配体积，每边可独立求和。若有近对，则树的最短边至多为该近距加 $O(1/R)$，再求和。所有 $y$ 可以这样使用 (2)，因为报告只加实线性场。

## 四次迹和两次 Poincaré

以下用 $F=\log(dP/d\Gamma)$，$C(Y)=\operatorname{Cov}(S\mid Y)$，$D_F=\nabla^2F$。按[三维密度稿 (2)][density]，
$$
       0\le K-E C(Y)\le K^2\quad\text{逐项},\qquad
       D_F=C(Y)-K H^{-1}.
$$
$K$ 的核以 $C_t(|x-y|+R^{-1})^{-p}$ 上盖，Schur 给统一算子范数。$K^2$ 的核则由
$$
                C_t(|x-y|+R^{-1})^{d-2p}
$$
上盖。把中间点按离两端最近距离分带，到一端不到半程时另一腿为原间距阶，余下按两腿较大距离分带，使用 $p<d<2p$。因此 $\operatorname{tr}K^4=\|K^2\|_{\rm HS}^2$ 一致有界，每行的平方积分有界，且 $\delta$ 近对角平方质量上极限为 $O(\delta^{3d-4p})$。

$P$ 有只依赖 $\|K\|_{\rm op}$ 的 Poincaré 和 Lipschitz 集中界，见[密度稿的观测过程][density]。这是用后验漂移的导数算子上盖与 Grönwall，未用三次迹。记 $T_3(Y)$ 为后验三阶累积量，按翻号它的均值为零。逐项在 $P$ 下两次应用 Poincaré，因 $\nabla C=T_3,\ \nabla T_3=T_4$，得
$$
      E|C_{ij}-E C_{ij}|^2
          \le C_t\sum_k E|(T_3)_{ijk}|^2
          \le C'_t\sum_{k,m} E|(T_4)_{ijkm}|^2 .                  \tag{5}
$$
于是 $E\|D_F\|_{\rm HS}^2\le C_t$。对一组格胞 $I$，投影记为 $P_I$，则
$$
 \begin{aligned}
 E\|P_I D_F\|_{\rm HS}^2+E|P_I\nabla F|^2&\le C_t\omega(I),\\
 \|P_I D_F\|_{\rm op}^2&\le C_t\delta^{d-p}
              \qquad(\operatorname{diam} I\le\delta,\ R\delta\ge1).
 \end{aligned}                                                       \tag{6}
$$
第一行的均值项用 $K-E C$ 的逐项界及
$\|P_I K^2H^{-1}\|_{\rm HS}\le\|P_I K^2\|_{\rm HS}$，梯度用其均值为零及 Poincaré。第二行由 $0\le C_{ij}\le K_{ij}$ 及
$\|P_I K\|_{\rm op}^2\le \|K\|_{\rm op}\|P_I K P_I\|_{\rm op}$ 给出。

对有界重叠的直径 $O(\delta)$ 的小块覆盖，可令每对距小于 $\delta$ 的格胞都在某一块。由 (4)–(5)，
$$
        \lim_{\delta\downarrow0}\limsup_R
                 \sum_I E\|P_I D_F P_I\|_{\rm HS}^2=0 .             \tag{7}
$$
为看清均值项，写 $K^2H^{-1}=K^2-K^3 H^{-1}$。$K^2$ 用刚证的近对角界，末项用 $\|P_I K^2\|_{\rm HS}\|K P_I\|_{\rm op}$。同一 (7) 对 $D_F+\nabla F\otimes\nabla F$ 及该算子左右各乘一次 $H$ 仍然成立。前者用
$$
        E|P_I\nabla F|^4\le C_t[\omega(I)^2+
                                      \delta^{d-p}\omega(I)]
$$
（对 $|P_I\nabla F|^2$ 应用 Poincaré 并用 (6)），后者把 $H$ 展为 $I+K$，多出的 $K$ 使收在该侧的小块投影有小算子范数。

## 恢复完整密度

具体引用[密度稿 (5)、(8) 及撤去全阶截断][density]。这里说明替换的全部输入。

* 上述梯度二阶矩取整个区域，结合高斯对数 Sobolev 给 $E_P F\le C_t$。$\|\nabla^2 F\|_{\rm op}\le 2\|K\|_{\rm op}$ 以及 $P,\Gamma$ 的 Lipschitz 集中给出某个 $\eta>0$ 上的 $E_\gamma (L^{1+\eta}+L^{-\eta})\le C_t$。$t$ 充分小时可取 $\eta\ge1$，这是[该稿 (5)][density]的好集和二阶 Taylor 界，其中只需一致 Fisher 界，现由 (6) 给出。
* 先取小 $t$。两腿高斯分部积分的 (8) 配合 (7) 排掉每一阶 Wick 张量的近对角平方质量。对固定阶三维论证中坐标轴投影互异的论证，换成[原格分离点矩的一致收敛][defect]，允许同一张平面。$K$ 在算子范数下的收敛来自近距行和与离对角收敛。故 Wick 张量在各固定阶强收敛。把 $t$ 换成任意固定正数只增加每一张量的确定倍率，随后白化也保留固定阶强收敛。
* 其余正交补的独立噪声保留在同一个白噪声空间。各 Hermite 阶固定后强收敛，加上上面密度的 $1+\eta$ 界，可先对密度加 Ornstein–Uhlenbeck 平滑，在足够大正时间用超收缩和几何尾，在任意正时间用有界全纯性。由 (6) 的统一 Fisher 界对平方根去平滑，所得 $L$ 在 $L^1$ 强收敛。参见[密度稿撤去全阶截断][density]。倒数、对数及相对熵用一致可积性。

## 相接的矩形与切线的比较

取普通面测度和两内域不交、可共边的矩形 $A,B$。$K_{AB}$ 强 Hilbert–Schmidt 收敛，因为跨边界小距 $\delta$ 的平方质量至多 $C_t\delta^{3-2p}$，在先取格距极限的意义下。对角块均有算子范数收敛。因此
$$
 I(Y_A;Y_B)=-\tfrac12\log\det(I-D^*D)
           +E_\gamma L\log L
            -E_\gamma L_A\log L_A-E_\gamma L_B\log L_B,\qquad
 D=H_{AA}^{-1/2}K_{AB}H_{BB}^{-1/2}
$$
在整个收敛列有极限，$L_A,L_B$ 用各自白化因子。这是[三维密度稿 (9)][density]的相同熵分解。对 $U$ 为固定强度带噪的平面报告，[输运稿 (1)–(2)](transport/score.md)的四个互信息及跨区导数估计因而也能用在普通共边矩形分区，不再要求中间有几何空隙。未使用该稿后面需要两向密度比较的 (3)。

取两枚实际切线在同一固定平面矩形上的带噪律。每份与各自同协方差高斯等价。如果协方差相同，则两份报告等价且两个方向的相对熵有限，由上面密度和对数的矩界。这说明固定信噪比的全分辨率报告之间不存在由高阶行为单独导致的奇异性。它没有说明两份报告相同。

[density]: ../20261211-tangent-uniqueness/entropy/density.md
[signal]: ../20261211-tangent-uniqueness/entropy/density.md
[power]: ../20261211-tangent-uniqueness/higher/bootstrap.md
[upper]: ../20261211-tangent-uniqueness/rigidity/upper.md
[defect]: ../20261211-tangent-uniqueness/fk/defect.md
[dss]: https://arxiv.org/abs/2107.09243
