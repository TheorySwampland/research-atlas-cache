# 稀疏壳上完整磁臂的相对下尾

这里直接估计有源加真空的完整分量，使用[非高斯子列稿 §3–4](../../20261211-critical-magnetic-path/paper/annulus.tex)的布标与平移。后面需要把阈值推到任意接近一，远端也不必位于坐标轴。采用[近端稿](fusion.md)的二点比较与梯度，不用其中的泡界 (B)。

## 声明

固定 $C_c^\infty(\mathbb R^3)$ 中非零非负 $\phi$，支撑于 $1<|u|_\infty<2$。取格点 $a$，近端 $i$，远端 $j$，$R_0=|i-j|_\infty$。记 $Q_{ij}$ 为 $ij+0$ 两色电流的完整源分量 $K$ 的自由耗尽律。取半径 $s$，设

$$
 W_s(v)=\frac{\phi((v-a)/s)}{\sum_u\phi((u-a)/s)G(a,u)},\qquad
 Z_s(K)=\sum_{v\in K} W_s(v),\qquad \nu_s(v)=W_s(v)G(a,v).
$$

$\nu_s$ 是概率。对每个 $0<\epsilon<1$，存在 $D_0<\infty,c_\epsilon>0$，使每个 $D\ge D_0$ 及任意 $k\ge1$、$k$ 个二幂半径满足

$$
 s_1\le R_0D^{-2k},\qquad s_{l+1}\le s_l/D,\qquad
 s_k\ge D(1+|i-a|_\infty)
$$

时都有

$$
 Q_{ij}\!\left(\sum_{l=1}^k Z_{s_l}(K)<(1-\epsilon)k\right)
                       \le e^{-c_\epsilon k}.                          \tag{1}
$$

所用壳之间允许有任意大的空隙，$s_1/R_0$ 留有余量以支付稀有条件下的远端移动。

## 远端移动

对内侧标记集 $M$ 取 $L_M(u,v)=E_{00}G_T(u,v)$，其中 $T$ 为双真空删去所有碰 $M$ 的完整分量后的余图。删点处补零。对 $M\subset i+[-R_0/8,R_0/8]^3$、$|h|_\infty\le R_0/8$，有

$$
 |L_M(i,j-h)-L_M(i,j)|
  \le C G(i,j)\left[\sqrt{|h|_\infty/R_0}+q(R_0)|M|\right].           \tag{2}
$$

平面取沿 $i,j$ 最大分离坐标的近中点格面，法向反射记为 $\theta$。在关于此面对称的盒内，限制标记分量都未触面，记所得量为 $L_M^+$。因为 $i$ 与远端分居两侧，$i$ 的源分量必到面，限制只读近侧记录。[§3 的镜面标记比较、远端移动](../../20261211-critical-magnetic-path/paper/reflection.tex)对这些同侧标记仍给

$$
 0\le L_M(i,v)-L_M^+(i,v)
     \le 2G(i,v)\sum_{w\in M}G(w,\theta w)
     \le C G(i,j)q(R_0)|M|
$$

于 $v=j,j-h$。平面边拆成相等半耦合，把两份电流在面上留下的奇偶作向量指标。近侧受限向量逐项不超过不受限的近侧向量，后一向量的范数平方为 $G(i,\theta i)$。两远侧向量之差的范数平方是

$$
 G(j,\theta j)+G(j-h,\theta(j-h))-2G(j,\theta(j-h)).
$$

在有限对称盒先用 Cauchy–Schwarz，再取自由耗尽。上式由相对梯度至多为 $Cq(R_0)|h|_\infty/R_0$，近侧范数平方至多 $C q(R_0)$，得到 (2)。所有余图期望及平移等式用[同稿 §3 的自由耗尽](../../20261211-critical-magnetic-path/paper/reflection.tex)解释，固定尺度时只涉及有限个站的标记。非轴向的改动只发生在此梯度估计。

## 小剂量时的条件一访

简记 $W_l=W_{s_l}$、$Z_l=Z_{s_l}$、$g=G(i,j)$。固定小参数 $0<t\le1$。在第 $l$ 步各站独立放均值 $t W_l(v)$ 的 Poisson 标记。$M_l$ 为前 $l$ 步全部标点，在同一份双真空中揭示并删去触标点的完整分量，余图为 $T_l$。独立取 $K\sim Q_{ij}$，令

$$
 L_l(v)=E G_{T_l}(v,j),\qquad F_l(K)=\exp(-t\sum_{u=1}^l Z_u(K)),
 \qquad p_l=E_{Q_{ij}} F_l.
$$

$T_0$ 为原图，$p_0=1$。先固定标点，按未触源的各个标记分量揭示，得到 $L_l(i)=gp_l$ 和

$$
 g E_{Q_{ij}}[F_l\mathbf1_{\{v\in K\}}]=
                    E[G_{T_l}(i,v)G_{T_l}(v,j)].                    \tag{3}
$$

两访的右侧上盖为同一个 $T_l$ 中两条次序磁链之和的期望，见[近端稿 (4)](fusion.md)。

给 $0<\eta<1/4$，同时归纳

$$
 p_l\ge a_0 p_{l-1},\qquad
 |L_l(i+h)-g p_l|\le\eta g p_l \quad(|h|_\infty\le4s_{l+1}),        \tag{4}
$$

末步约定 $s_{k+1}=s_k/D$。$a_0\in(0,1)$ 可预先选定，与 $t,\eta,D,k$ 无关。起步的位移估计由原梯度得到。由归一化与梯度，

$$
 \sum_v W_l(v)G(i,v)=1+O(1/D),\qquad
 \sup_u\sum_v W_l(v)G(u,v)\le C,\qquad \sum_v W_l(v)\le C/q(s_l).
$$

第二项用近区行和 $\chi_{Cs_l}$ 与远区点态界。给 $Q_{ij}$ 乘密度 $F_{l-1}/p_{l-1}$，记期望 $E_l^*$。在 (3) 对第一腿使用全图上盖，对第二腿应用 (4)，得 $E_l^* Z_l\le C$。由 Jensen 得 $p_l\ge e^{-C}p_{l-1}$，可取 $a_0=e^{-C}$。

将 $L_l(i+h)$ 平移回 $i$，同时平移所有标点，再把 $j-h$ 换回 $j$。由 (2) 及 $q(R_0)E|M_l|\le C\sum_{u\le l}s_u/R_0\le CD^{-2k}$，第二次换端的代价至多 $CgD^{-k}$。标点移位的费用用 $F_l$ 的乘积差逐步展开，第 $u$ 步保留未移的前 $u-1$ 个因子，之后的因子用一上盖。因 $W_u$ 光滑，结合 (3) 及 (4)，这项除以 $g$ 后至多

$$
 t E_{Q_{ij}}\!\left[F_{u-1}\sum_{v\in K}|W_u(v+h)-W_u(v)|\right]
                   \le C p_{u-1}|h|_\infty/s_u.
$$

具体地，系数差至多 $C|h|_\infty/(s_u\chi_{s_u})$，位于 $i$ 的 $4s_u$ 盒内，先以 $G(i,v)$ 上盖第一腿再求行和。总误差除以 $g p_l$ 后至多 $C(a_0D)^{-k}+C\sum_{h'\ge1}(a_0D)^{-h'}$，$D$ 充分大即小于 $\eta$。这完成 (4)。

要取下界，对 $v$ 在第 $l$ 个壳，控制

$$
 E[(G(i,v)-G_{T_{l-1}}(i,v))G_{T_{l-1}}(v,j)] .
$$

在每一步，先放标记，再依序揭示每个标点所在的完整分量。在一次揭示前的图 $T$，写 $A=G_T(i,v)$、$B=G_T(v,j)$。若揭示使 $A$ 下降 $\Delta A$，上述乘积的增加至多 $B\,\Delta A$；给定揭示历史及标点 $w$，$E\Delta A=G_T(i,w)G_T(w,v)$。已揭示点按零计。在第 $u<l$ 步把 $B$ 用本步开始时的值上盖。新标点独立，故该步把期望提高至多

$$
 t L_{u-1}(v)\sum_w W_u(w)G(i,w)G(w,v)
                \le C g p_{u-1} G(i,v)\,s_l/s_u .
$$

最后一步用 $G(w,v)/G(i,v)\le C s_l/s_u$。各步之和除以 $g p_{l-1}G(i,v)$ 可由 $C\sum_{j'\ge1}(a_0D)^{-j'}$ 上盖。于是增大 $D$ 后，(3) 的两腿乘积期望至少为 $(1-2\eta)g p_{l-1}G(i,v)$。这一估计保留了同一份余图。

选择 $\eta$ 足够小再令 $D$ 充分大，即得 $E_l^* Z_l\ge1-\epsilon/4$。对两访上盖，只在最后一条接远端的腿保留余图并用 (4)，另外两条腿用全图，得到

$$
 E_l^* Z_l^2
 \le C\sum_{v,w}W_l(v)W_l(w)G(i,v)G(v,w)\le C_2 .
$$

因 $e^{-u}\le1-u+u^2/2$ 于 $u\ge0$，固定充分小的 $t>0$，有 $p_l/p_{l-1}\le 1-t(1-\epsilon/2)$。乘完全部步后再用指数 Markov 即得 (1)，可取 $c_\epsilon=t\epsilon/2$。阈值接近一用的是 $W_l$ 的精确归一化与小剂量，不以固定剂量下某个正阈值代替。
