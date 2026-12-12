# 只配本半径及其一次变化能决定什么

ising-10，Lacia。采用[零时检验](static.md)全部候选前提。固定一条实际切线并按 $K(1)=1$ 定单位。置 $v_{r,x}=\tau_{xe_1}v_r$，本页 $x$ 为实数，$F,U$ 均限制到这条轴。定义
$$
        E(r,s,x)=\langle J_1v_r-r\partial_1 v_r,v_{s,x}\rangle .
$$
假设在每一个 $r>0$ 和 $x>0$，有
$$
   \boxed{\qquad E(r,s,x)=o(|r-s|),\qquad
              E(s,r,x)=o(|r-s|)\qquad(s\to r). \qquad}              \tag{1}
$$
等价地，可只要求 $E(r,r,x)=\partial_s E(r,s,x)|_{s=r}=0$。事实上正半径局部为解析型族，按[低谱有限性](../../20261211-tangent-uniqueness/harnack/rotation/count.md)及[首态单重](../../20261211-tangent-uniqueness/harnack/rotation/ground.md)，取围住该谱点的固定小圆，用共同型域上预解式的 Neumann 级数得到谱投影的局部解析性。将投影作用到一枚固定有正重叠的向量后归一即可解析取向。$E$ 的第一项按型配对，第二项按位置差商，可把一次水平导数的型配对用谱锥 $|\mathbf P|\le A$ 估计。故可在对角恒等式上同时微分两参数。

## 必然的幂及系数

只用 (1)，已有某个 $2\alpha\le d\le2\beta$ 满足
$$
 \boxed{\begin{aligned}
       &\lambda_r=d,\qquad K(x)=x^{-d},\\
       &F_{rr}(x)=(1+x^2/(4r^2))^{-d/2},\qquad
        U_{rr}(x)=\frac{2dr}{4r^2+x^2}F_{rr}(x).
 \end{aligned}}                                                     \tag{2}
$$
此式只指这条切线的二点和同半径首态，并未证明该切线有尺度律。全体原格无需纯幂假设。

由两份推进配对及本征方程互测，对 $r\ne s$ 精确有
$$
 \begin{aligned}
   x U_{rs}+(r+s) F_{rs}'&=E(r,s,x)+E(s,r,x),\\
   (h(r)-h(s)) F_{rs}
      &=(r^2-s^2-x^2)U_{rs}+2x[E(r,s,x)-r F'_{rs}] .
 \end{aligned}                                                      \tag{3}
$$
撇号为 $x$ 导数。消去 $U$ 再除 $r-s$，误差为 $o(1)$，得到
$$
          (4r^2+x^2)F_{rr}'(x)=-x h'(r)F_{rr}(x).
$$
故 (2) 第二行以 $d_r=h'(r)$ 代 $d$ 成立。与[零时稿](static.md#远处水平平均消去系数)一样，水平不集中给 $0<d_r\le2\beta<2$。

将单位半径改为 $L$，按 07 [磁归一 (1)](../../20261211-ising-c4-07-radial-comparison/exterior/record.md)中 $\psi$ 作水平平均，按 t16v 讨论时指出的同半径方法，
$$
   c_r g_X(L)\le \|v_r(\psi_L)\|
          \le C_{r,\epsilon}L^\epsilon g_X(L),\qquad
                  g_X(L)=\sqrt{K(L)},\qquad L\to\infty .
$$
确实换元后 $Z_{X_{[L]}}(r/L)$ 夹在 $g_{X_{[L]}}(r/L)^{-1}$ 的常倍与 $C_\epsilon(L/r)^\epsilon$ 倍之间，且 $g_{X_{[L]}}(r/L)=g_X(r)/g_X(L)$，新单位的 $\xi(\psi)$ 范数有正上下盖。左侧中间量按第二行恰为 $L^{-d_r/2}$ 量级。因此 $-\log K(L)/\log L$ 必有极限 $d_r$，所有 $r$ 同一个 $d$。由 $h'$ 恒定及 $\lambda_r$ 有界便得第一项。最后让 $r\downarrow0$，用 (2) 的同半径公式对任意两枚窗各取一次平均，除掉 $\psi$ 下的方差。由磁归一强极限，面二点与 $|x|^{-d}$ 成比例，$K(1)=1$ 固定比例。滑动幂给出 $d$ 的范围。

## 哪一项还看不到

令 $w_r^x=(2r)^{-d/2}v_{r,x}$，$u_r^x$ 为真实正高度磁点预测。在单个水平位置上，即使对全部 $r,s$，也有
$$
     \langle A^{1/2}w_r^0,A^{1/2}w_s^0\rangle
                   =\frac d{r+s}\langle w_r^0,w_s^0\rangle ,
                                                                    \tag{4}
$$
这是 (3) 在 $x=0$ 的本征方程互测，$r=s$ 用连续性。它没有确定右边交叉内积。固定半径时 (2) 则给出
$$
  \begin{aligned}
     \|w_r(f)\|&=\|u_r(f)\|,\\
     \|A^{1/2}w_r(f)\|&=\|A^{1/2}u_r(f)\|
  \end{aligned}
$$
对每枚真面测试窗 $f$ 成立。一般两条向量曲线只知在每一半径同范数、同型值，不能在不同半径套极化。若能补出[零时稿 (7)](static.md#从静态核到分布值的入口)中的交叉项，才可直接用该稿的预解式取等。本文没有把首态伸缩射线的夹角留数当成零。
