# 有号实源磁荷及梯度在低维测度上的延拓

原格磁单位取 $u_R\asymp1/g_R$，$R\to Z$ 沿给定实际磁切线。用[加厚稿 (4)](saturation.md)的格上 Hessian 界、[有序相对投影 (1)](../../../20261211-ising-kac-fold/extremal/order.md)、[磁荷极限 (1)–(4)](../../transport/charge.md)和[滑动幂](../../rigidity/upper.md)。保留其候选前提。取 $1/2<a\le b<3/4$ 为滑动幂下、上指数。注意这是磁荷及其真实倾斜导数的延拓，不断言场对该测度的线性读数在二次范数中存在。

## 结论

设原格上实权 $\mu_{R,i}$ 的物理测度 $\mu_R=\sum_i\mu_{R,i}\delta_{i/R}$ 均支在同一紧集内，对某 $d>b$ 满足
$$
      |\mu_R|(Q_r(x))\le M r^d
                  \quad(R^{-1}\le r\le1),\qquad
                \mu_R\Rightarrow\mu .                              \tag{1}
$$
此处 $r$ 用物理单位，$|\mu_R|$ 是总变差测度。令 $L(h)$ 为原格有号实场下的磁荷，$b_i(h)=\partial_iL(h)$。则有唯一的量 $Q_Z(\mu)$ 和连续函数 $s_Z(\mu,x)$ 使
$$
      \boxed{\quad
        \frac{L(u_R\mu_R)}{u_R}\longrightarrow Q_Z(\mu),\qquad
        b_i(u_R\mu_R)\longrightarrow s_Z(\mu,x)
                         \quad(i/R\to x).\quad}                    \tag{2}
$$
梯度收敛在紧集上一致。$0\le s_Z\le1$。两项只依赖 $Z,\mu$ 及所读位置。对另一份满足同类上界的有号实测度 $\nu$，
$$
       \frac{d}{dt} Q_Z(\mu+t\nu)
                  =\int s_Z(\mu+t\nu,x)\,d\nu(x)
                                               \qquad(t\in\mathbb R).\tag{3}
$$
允许 $d=1$ 的直线或曲线上的有界密度，曲线需有 (1) 给出的局部长度上盖。相较于[扣除方差后的整函数](../../fk/defect.md)，本页在实轴上只要求 $d>b$，没有取得其完整复平面配分极限。

## 位置模

有限支撑任意实场下，FKG 和实场协方差比较给 $0\le b_i\le1$。由[梯度稿 (3)](../../../20261211-ising-kac-fold/derivative.md)，
$$
             |\partial_j b_i(h)|\le C g_{1\vee|i-j|_\infty} .
$$
因此在物理半宽 $t\le1$ 邻域内撤掉全部场，中心梯度改变至多
$$
            C u_R\sum_{|j-i|\le Rt}|\mu_{R,j}|\,g_{1\vee|i-j|}
                                      \le C M t^{d-b} .             \tag{4}
$$
$t\ge1/R$，按二幂求和即得。对距中心 $\le tR/2$ 的其它站亦可用同一个撤场盒，只需改大常数。

两站间距为 $s\ge1$ 格且 $s\ll tR$ 时，在撤场后的完整盒中用[有序相对投影](../../../20261211-ising-kac-fold/extremal/order.md)。两枚自旋先分别取半宽 $s$ 的无场盒壁预测，磁荷均为一，绝对一阶范数至多 $C g_s$。在梯度比较 (1) 中两者的主项相消。给外端施任意原有实场后用 FKG 与远端自旋配对，两处的 $b$ 之差至多 $C(s/(Rt))^\gamma$ 乘其中作为盒心的 $b$，后者至多一。取
$t=(s/R)^{\gamma/(d-b+\gamma)}$，并在比例不小时直接用有界性，得
$$
             |b_i(u_R\mu_R)-b_j(u_R\mu_R)|
              \le C_M (|i-j|/R)^\alpha,\qquad
              \alpha=\frac{\gamma(d-b)}{\gamma+d-b}>0 .            \tag{5}
$$
此处控制所有真实背景，不要求局部各站同号。

## 传向测度

对满足共同 (1) 的两张格表，在它们之间作直线插值。按 (5) 配对差测度可得
$$
    |L(u_R\mu_R)-L(u_R\nu_R)|/u_R
            \le C_M \|\mu_R-\nu_R\|_{(C^{0,\alpha})^*}.           \tag{6}
$$
这里对偶范数在固定大紧盒中取上确界，函数以上确界范数与 Hölder 半范数之和定标。网点函数可按距离的 $\alpha$ 次幂作同常数延拓，再夹在 $[0,1]$ 中。该对偶范数在总变差有界的弱收敛列上趋零，由测试族的一致紧性。

将极限测度以半宽 $\epsilon$ 的标准非负光滑窗卷积，再按格胞积分回格点。所得表对 $R$ 充分大仍有共同的 (1)，与 $\epsilon$ 无关，且 $\epsilon\downarrow0$ 时物理测度弱趋于 $\mu$。按 (6) 先用固定 $\epsilon$ 的[软场传递](../../transport/charge.md)，再送 $\epsilon$ 至零，得到 (2) 第一项。任意满足连续版本 (1) 的 $\mu$ 本身可按格胞积分实现。

按 (5) 对梯度取一致子极限。与固定光滑紧支 $v$ 配对，格上用 $u_Rv_R$ 作实方向，其中 $v_R$ 是格胞质量。由 (4) 的同一求和及全支撑有界性，梯度关于此剂量有统一 Lipschitz 上盖。因此固定剂量下的磁荷收敛使零处导数收敛，配对值唯一。所有光滑 $v$ 识别同一连续极限，得 (2) 第二项。对任一 $\nu_R$ 亦满足 (1) 时，同样的剂量 Lipschitz 估计仍适用。把极限连续梯度配对其弱极限，得到 (3)。这种证明不会在方差发散时将线源的原始指数权直接传到连续场。

## 一类平衡的实源

若 $\mu$ 是支在 $K$ 上的概率，且对每个 $x\in K$ 和 $0<r\le1$ 有
$$
                        c r^d\le\mu(Q_r(x))\le C r^d ,
                                    \qquad d>b ,
$$
则
$$
                      \lim_{t\to\infty}Q_Z(t\mu)=C_Z(K).           \tag{7}
$$
这里 $C_Z(K)$ 可用[连通硬钉稿的固定网格胞外逼近](hausdorff.md)定义，未要求 $K$ 连通。更具体地，存在 $\delta>0$ 使差为 $O(t^{-\delta})$。

取格胞质量表 $\mu_R$，支撑 $A_R$。固定大 $t$，按格长 $r$ 令
$$
                    t u_R (r/R)^d g_r\asymp 1.
$$
取最大的二幂 $r\le c_0R$ 使左侧至多一，$c_0$ 固定充分小。固定 $t$ 后 $R$ 充分大时存在，$r\to\infty$，且 $r/R\gtrsim t^{-1/(d-b)}$，$r/R\lesssim t^{-1/(d-a)}$。由相邻倍率可比，左侧亦有正下界。用此半径在[加厚稿 (6)–(7)](saturation.md)取 $h=t u_R\mu_R$。质量下盖来自下正则性，局部势上盖于二幂和 $C t u_R (r/R)^d g_r$。若 $A_R\subset B\subset A_R^{+l}$ 且 $l\le r$，得到
$$
       L(B)-L(tu_R\mu_R)
             \le C t\frac{d}{dt}L(tu_R\mu_R).                      \tag{8}
$$
(8) 可在 $1\ll t\le T$ 上统一使用，只须先选 $l/R$ 为 $T^{-1/(d-b)}$ 的充分小倍，再取 $R$ 大。以 $B$ 为固定细格胞外逼近，可确保该包含。由 (8) 对剩余差积分，归一误差在 $t=T$ 时至多 $C T^{-1/C}$。先送 $R$ 至无穷。由于各个固定细度 $B$ 的极限只依赖 $Z$，且可将细度任取更小，按嵌套外逼近即得 (7) 及幂误差。也可取 $B=A_R$ 对比，两种得到的极限一样。单调性及 (2) 第一项控制积分的起始差。
