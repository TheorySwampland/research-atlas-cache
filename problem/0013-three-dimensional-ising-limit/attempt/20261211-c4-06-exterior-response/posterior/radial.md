# 纵向余项的动量导数和一个剪切谱恒等式

**ising-06，Lacia，版本 1，2026-12-12 UTC。** 承接[纵向稿 (1)–(10)](longitudinal.md)的设定和候选输入，另用 05 端[仿射消项 (1)][affine]及[标架联络 (1)–(2)][frame]。在单条实际切线上工作。记 $r=|k|>0$，$n=k/r$，$\theta$ 为 $n$ 的方向角。$R$ 是纵向稿的二阶矩阵核，$R_I$ 是其迹，$\mathcal N$ 是 05 的三点核，均为真实面能量产生的核。一个具体的原点延拓取下式为 Fourier 变换，
$$
     \widehat R(k)=\int_{\mathbb R^2}
           [\cos(k\cdot x)-1+(k\cdot x)^2/2]R(x)\,d^2x .
$$
由于 $|R(x)|\le C|x|^{-5}$，它为 $O(r^3)$，并可作一次连续导数。以面测试反演时，被减的三项只在原点起作用。由[纵向稿 (2)](longitudinal.md)的唯一性，
$$
                 \mathcal P_X(k)=-k^\top\widehat R(k) k .
                                                                    \tag{1}
$$
用 $\widehat R_I$ 表 $\operatorname{tr}\widehat R$。

## 结论

记
$$
       W(k)=P_0(e^{-ik\cdot x}-1+i k\cdot x+(k\cdot x)^2/2)
                       =r^2D_n(k),\qquad
       \mathcal P_X(r)=\|W(k)\|^2/2 .
$$
这里 $P_0$ 是标记点为原点的能量向量映射。$W$ 为 $C^1$，且
$$
 \boxed{\qquad
      \|\partial_{k_1}W\|^2+\|\partial_{k_2}W\|^2
                  =2\widehat R_I(k)+\frac4r\mathcal P_X'(r).
       \qquad}                                                       \tag{2}
$$
由此得到一个只涉及剪切质量谱、迹符号及标架导数的等式。取 $L(k,t)=V_{33}(k,t)/r^2$，$Q_n(t)=v_0((n\cdot x)^2/2,t)$，$\Pi_k$ 为 05 [标架][frame]中三列应力的像投影，不是整个真实面梯度的像投影。定义
$$
     F(k)=\lim_{t\downarrow0}(1-\Pi_k)\partial_\theta L(k,t).
$$
此极限存在，且对每个 $r>0$，
$$
 \boxed{\qquad
    \frac{2}{r^2}\widehat R_I(k)
      +r^2\|\partial_r D_n(k)\|^2+\|F(k)\|^2
              =2\int_0^\infty\frac{r^2}{r^2+m^2}\,d\rho_{2,X}(m).
       \qquad}                                                       \tag{3}
$$
特别地右边与 $r$ 可比。$R_I=0$ 时，右边是两份额外方向的导数平方和，**不能**从迹的零值推出这些导数各自为零。

## 三点核里的同一份差

置 $h(x)=e^{-ik\cdot x}-1+i k\cdot x$。有
$$
                    \partial_{k_i} W(k)=-iP_0(x_i h(x)).
$$
确实在半径 $s$ 环，乘上固定尺度分割后 $x_i h(x)$ 的上确界加 $s$ 倍一阶导上盖至多 $C\min(s^3,s^2)$，在 $k$ 紧集上一致。按[单点势 (3)][potential]，能量向量的范数至多再乘 $Cs^{-5/2}$，从而可逐项微分。这也给 $r\partial_r$ 和 $\partial_\theta$ 对 $D_n(k,t)=L(k,t)+Q_n(t)$ 的作用逐点强收敛到相应的 $D_n(k)$ 导数。每个固定环在固定紧频段使用[纵向稿 (6)](longitudinal.md)，两头的一致可和上盖只用一阶权导数。

在[仿射消项 (1)][affine]同时取 $f_i(x)=x_i h(x)$，按复内积作极化并求和。对角权中 $|x|^2$ 的分母被 $\sum_i x_i^2$ 消去，得到
$$
       \sum_i\|\partial_{k_i}W\|^2
                =\tfrac12\,\mathrm{pv}\iint
                      x\cdot y\,|h(x)-h(y)|^2\,\mathcal N(0,x,y)
                                                       \,d^2x\,d^2y .
                                                                    \tag{4}
$$
下一段核对主值截断，特别是可以用关于三边全对称的同一截断。

取径向光滑 $0\le\zeta\le1$，在 $\epsilon\le u\le R$ 上为一，支在 $[\epsilon/2,2R]$，且 $u|\zeta'(u)|\le C$。用 $\zeta(|x|)\zeta(|y|)\zeta(|x-y|)$ 作截断。下述估计对它以及把 $h$ 先换成 $\zeta h$ 后所用的原主值都一致。

* $|x|,|y|\asymp s$ 时，$|h(x)-h(y)|\le C\min(s,1)|x-y|$，对带截断的两点亦同。用 $|\mathcal N|\le C(|x||y||x-y|)^{-3}$ 得此档总费用至多 $C s^{-1}\min(s^2,1)$，对小、大端均可和。
* $|x|\asymp b\ll s\asymp|y|$ 时，绝对费用的粗界仍是 $C s^{-1}\min(s^2,1)$，但没有 $b/s$ 幂。按[融合 (1)][fusion]，把 $\mathcal N$ 换为 $j(|y|) J(|x|)$ 的误差另获 $(b/s)^\eta$。在首项上可把 $|h(x)-h(y)|^2$ 换成 $|h(y)|^2$，把 $\zeta(|x-y|)$ 换成 $\zeta(|y|)$，两笔误差另获 $b/s$。此时 $x\cdot y$ 关于 $x$ 的方向平均为零。$x,y$ 交换同理。

其中各环自身用径向分割。于是先限制 $f_i$ 的支撑，再去掉限制，得 (4) 的所述对称截断版本。这些估计也说明将 $\mathcal N$ 换成同一份三边截断后的核 $\mathcal N_*$ 时，
$$
            R_{*,ij}(x)=\tfrac12\int y_i (y_j-x_j)
                                      \mathcal N_*(0,x,y)\,d^2y
$$
满足 $|R_*(x)|\le C|x|^{-5}$ 且 $R_*\to R$ 于几乎处处的 $x\ne0$。这是[纵向稿 (4) 后](longitudinal.md)的对称矩阵表示，反射使右边对称。具体地，$y$ 靠近 $0$ 或 $x$ 的线性项在径向首项消去，截断移动只付小半径除以 $|x|$；远处的二次增长由两个三次逆距离上盖支付。

## 重排三边

置 $a=k\cdot x,\ b=k\cdot y,\ u=a-b$。精确恒等式为
$$
 |h(x)-h(y)|^2
  = 2(1-\cos u)-u^2
           -2u\big[(\sin a-a)-(\sin b-b)\big] .
$$
在 (4) 用 $\mathcal N_*$。首两项用 $x-y$ 作变量，三点核的平移、全对称性把 $x\cdot y$ 积成 $2 R_{*,I}(x-y)$。末项先交换 $x,y$，合成 $-2 x\cdot y\, u(\sin a-a)$，这里已计 (4) 的系数。固定 $x$ 时
$$
                \int x\cdot y\,u\,\mathcal N_*(0,x,y)\,d^2y
                                  =-2x_i k_j R_{*,ij}(x).
$$
把两式相加再去掉截断，可由 $C|x|^{-5}\min(|x|^4,|x|^2)$ 的可积上盖控制。得到
$$
   \sum_i\|\partial_{k_i}W\|^2
          =-2\widehat R_I(k)-4k_j\partial_{k_i}\widehat R_{ij}(k).
$$
写 $\widehat R=A nn^\top+B(I-nn^\top)$。则
$$
     k_j\partial_{k_i}\widehat R_{ij}=r A'+A-B
              =rA'+2A-\widehat R_I,\qquad A=-\mathcal P_X(r)/r^2 .
$$
这就证明 (2)。

## 零动量的角导数

下文用 $Q(t)=Q_{I,0}(t)$。需要的实内积是
$$
        \lim_{t\downarrow0}(Q(t),D_n(k,t))=-\widehat R_I(k)/r^2 .
                                                                    \tag{5}
$$

以下用[真面能量域 (1)–(2)](domain.md)证明 (5)，以免在两个高度不同的双通量上使用非一致的估计。该稿的 $N_X(k)$ 在 $\operatorname{Dom}\Lambda_k^\sigma$ 中有 $C r^{1+\sigma}$ 的半范数上盖。由[标架 (1)][frame]，$U_{33}(k,t)$ 在 $\Lambda_k^{-\sigma}$ 范数中有极限，且
$$
    \|\Lambda_k^{-\sigma}U_{33}(k,t)\|_k^2
               \le r^4\int (r^2+m^2)^{-1/2-\sigma}\,d\sigma_*(m)
               \le C r^{4-2\sigma},
       \qquad d\sigma_*=\tfrac12(d\rho_2+d\rho_0/4).
$$
取极限的范数误差还可多付 $C(rt)^{\sigma/2}$，由 $1-e^{-v}\le C v^{\sigma/2}$。因此
$$
      \tfrac12\lim_{t\downarrow0}(N_X(k),U_{33}(k,t))_k
                =\lim_{t\downarrow0} r^2(D(k),L(k,t))
                =\widehat R_I(k).
                                                                    \tag{7}
$$
第一等号用[投影稿 (1)](projection.md)的 $D(k)$。第二等号因左边是 $O(r^3)$ 的偶符号，在原点外按[纵向稿 (3)](longitudinal.md)给 $R_I$，两种延拓相减的多项式按三次上盖和偶性必为零。等号逐点成立，因 $D$ 连续、正高度标架连续、逼近在紧频率环一致。

按[纵向稿 (3) 的证明](longitudinal.md#与真面法向读数配对)，在 (7) 的中项可将 $D(k)$ 换为 $T(k,t)-Q(t)$。由迹与剪切的正交，
$$
  (T(k,t),L(k,t))=-\tfrac14\int e^{-2t\sqrt{r^2+m^2}}d\rho_0(m)
              =-\tfrac12\|Q(t)\|^2+o(1).
$$
又 $(Q(t),Q_n(t))=\|Q(t)\|^2/2$，由四分之一转和两个正交方向的二次权之和。代入 (7) 即得 (5)。

## 拆出角联络

把 (2) 改写为
$$
  \frac{2}{r^2}\widehat R_I
         =r^2\|\partial_r D_n\|^2+
                        \|\partial_\theta D_n\|^2-4\|D_n\|^2 .
                                                                    \tag{8}
$$
为简洁写 $D_t=D_n(k,t), L_t=L(k,t), Q_{n,t}=Q_n(t), Q_t=Q(t)$。有
$$
 \begin{split}
      \|\partial_\theta D_t\|^2-4\|D_t\|^2
       =\|\partial_\theta L_t\|^2-4\|L_t\|^2
                         -\|Q_t\|^2-4(Q_t,L_t).
 \end{split}                                                        \tag{9}
$$
确实两列向量同时旋转，内积与 $\theta$ 无关。把 $Q_{n,t}$ 的角导数从一槽移到另一槽时得到反号，而 $(\partial_\theta^2+4)Q_{n,t}=2Q_t$。例如对交叉项只需对 $(L_t,\partial_\theta Q_{n,t})$ 作一次导数。此式对**任意两高度之差**仍成立，即同时把 $D_t,L_t,Q_t$ 换成在 $t$ 和 $s$ 的差。

由[标架联络 (2)][frame]，
$$
    \|\Pi_k\partial_\theta L_t\|^2
       =2\int \frac{m^2}{r^2+m^2} e^{-2t\sqrt{r^2+m^2}}d\rho_2(m).
$$
从 (9) 及 (5) 得到
$$
 \begin{split}
     \|\partial_\theta D_t\|^2-4\|D_t\|^2
         ={}&\|(1-\Pi_k)\partial_\theta L_t\|^2
             -2\int\frac{r^2}{r^2+m^2}d\rho_2(m)
                  +\frac4{r^2}\widehat R_I(k)+o(1).
 \end{split}                                                        \tag{10}
$$
这里 $-4\|L_t\|^2$ 的迹部分为 $-\int e^{-2t\sqrt{r^2+m^2}}d\rho_0/2$，与 $+\|Q_t\|^2$ 只差 $o(1)$，剪切部分和所投角导数相减后用可积的 $r^2/(r^2+m^2)$ 支配。联立 (8)、(10) 得 (3) 中平方范数的等式，尚须核对角余项强收敛。

## 高度上的强收敛

取 $t/2\le s\le t\le1$，$k$ 固定。以下 $\Delta$ 表 $t$ 值减 $s$ 值。由[纵向稿 (7)](longitudinal.md)及本页第一个微分估计，
$$
       \|\Delta D\|+\|\partial_\theta\Delta D\|\le C_k\sqrt t,
       \qquad
       |(\Delta Q,\Delta D)|\le C_k\sqrt t .
$$
核对第一项中的角导数速率。在小环 $b\le1$，$x_i h$ 的二阶尺度范数至多 $C_k b^3$，在大环 $b\ge1$ 至多 $C_k b^3$ 亦成立，因两次相位导数只付 $b^2$。故[纵向稿 (6)](longitudinal.md)给各档 $C_k b^{1/2}\min(1,t/b)$，总和 $O_k(\sqrt t)$。第二个内积用 $\Delta Q$ 范数至多 $C t^{-1/2}$，而 $\Delta D$ 只取偶部后至多 $C_k t$。

使用 (9) 的差版本，并以 $\Delta L=\Delta D-\Delta Q_n$ 改写末项，则
$$
 \begin{split}
    \|(1-\Pi_k)\partial_\theta\Delta L\|^2
       ={}&\|\partial_\theta\Delta D\|^2-4\|\Delta D\|^2
             +4(\Delta Q,\Delta D)\\
        &+2\int \frac{r^2}{r^2+m^2}
                  (e^{-t\lambda}-e^{-s\lambda})^2d\rho_2(m)\\
        &+\tfrac12\int\big[(e^{-t\lambda}-e^{-s\lambda})^2
                               -(e^{-tm}-e^{-sm})^2\big]d\rho_0(m),
       \qquad \lambda=\sqrt{r^2+m^2}.
 \end{split}
$$
第二行在 $m\le1/t$ 用 $C t^2\lambda^2$ 上盖平方，在 $m>1/t$ 直接用一，费用 $C_k t$。第三行由平方差的绝对值至多 $C t(\lambda-m)e^{-tm/2}$ 得 $O_k(t(1+|\log t|))$。于是左边至多 $C_k\sqrt t$。取平方根后二幂档可和，且同档任意两个高度均有同样上盖。故 $F(k)$ 在范数中存在，证毕。

**范围与版本**　(7) 给出的迹符号还满足 $|\widehat R_I(k)|\le C r^3\mathfrak a_X(1/r)$，在能量域上盖中保留振幅即可。但 (3) 的两个非负项之和同右侧之间目前没有所需的单向比较。所用纵向稿 1c774a97340c、真面能量域 f35ff6e4ed39、05 仿射 325892d856f8、单点势 7b461bd8b6f6、标架 6751e1b2a50f。未由此排除非尺度律切线。

[affine]: ../../20261211-ising-c4-05/energy/affine.md
[potential]: ../../20261211-ising-c4-05/energy/potential.md
[frame]: ../../20261211-ising-c4-05/evolution/frame.md
[fusion]: ../../20261211-ising-c4-05/energy/fusion.md
