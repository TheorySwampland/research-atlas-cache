# 端点角响应中任意固定的质量窗

Lacia。取[左磁腿 (1)–(4)](side.md)和[总动量 (1)–(5)](total.md)的候选输入，包括 02 [全自旋首项 (1)][uniform]与[单磁系数 (1)–(4)][face]。本页接 02 [固定测试 (2)][fixed]，仍用其第二槽线性。所有断言逐条实际切线，不用倍率平均。

## 分解

取分离横窗 $I<J$，$r=z-y,\ \ell=Y-y,\ w=\ell/r$，$\eta\in C_c^\infty(I\times J)$。$\chi$ 是在零附近为一的左端窗，支在 $|\ell|<\inf r/2$。沿用[斜率稿](slope.md)的
$$
    b_\chi=\int \chi(Y-y)\eta(y,z)\zeta_{y,z}(Y)\,dY\,dy\,dz,\qquad
    B_q=\frac{2MS}{q^2+M^2},\qquad
    U_q=\frac{q^2}2\Lambda^2 Z_q .
$$
$M,S$ 为内部质量和静止自旋，$Z_q$ 是调和剪切波。$\mathcal L_X(r,\ell)$ 是[线段配对](../shellflux/bridge.md)中的内段密度，$r\mathcal L_X(r,rw)=D_X(r,w)$。$X_q=\sigma_{-\log q}X$，$c_U$ 是奇内部空间低质量的磁首项泛函。对 $\varphi\in C_c^\infty((-1,\infty))$ 定义
$$
    A_U(\varphi;w)=c_U\!\left(
           \mu_U(e^{-ix}) J_U\!
              \left[\varphi\!\left(\frac{n^2+w}{1-w}\right)\right]\right),
          \qquad 0<w<1,                                             \tag{1}
$$
其中 $n$ 是单磁质量。用实偶结构可把 $e^{-ix}$ 换成 $\cos x$，因 $c_U$ 和 $J_U$ 都在横反射偶部。设 $h$ 是光滑紧窗，$y+\operatorname{supp}h$ 对所用 $y$ 紧含在开隙。则
$$
 \boxed{\begin{aligned}
  \left\langle b_\chi,h(B_q)\varphi(M^2/q^2)U_q\right\rangle
        ={}&-\frac12\int\overline{\eta(y,z)}
                \int_0^r (1-w)h(\ell)\mathcal L_X(r,\ell)
                              A_{X_q}(\varphi;w)\,d\ell\,dy\,dz\\
           &+O(q^{-\epsilon}) .
 \end{aligned}}                                                     \tag{2}
$$
有某个 $\epsilon>0$，不需知道数值。给定支撑盒时误差只花有限阶光滑半范数。$\eta$ 与 $h$ 可换成联合光滑测试 $\eta(y,z,\ell)$，约定先用张量扩张，$\ell$ 变量的测试仍作用在 $B_q$ 上。可用分片把角支撑放到任意严格内段 $0<\ell<r$，不要求各片共用大横窗。

确实，先取实测试，令 $g=1$ 在 $\eta$ 的第一坐标支撑上。取 $\gamma$ 紧支在一的邻域，$\int\gamma(b)db/(4\pi)=1$。在总动量稿 (5) 和左磁腿稿 (1) 中同时选
$$
             i(Y)=h(Y-y),\qquad m(x)=\varphi(2b x-1).
$$
这里 $y,b$ 是两稿积分变量，代入要在等式线性化以后作。具体在固定盒中将 $h(Y-y)$ 于 $y$ 展开，系数作横质心窗，$y$ 相位归入 $\eta$。将 $\varphi(2b x-1)$ 在 $b$ 上作同样的光滑展开，系数作 $m$，相位归入 $\gamma$。其 $x$ 支撑统一留在正紧段。两稿的固定阶费用可和。于是 (5) 的 $i(y+B_q)$ 恰为 $h(B_q)$，$m$ 的自变量给 $\varphi(M^2/q^2)$。左腿公式中则为
$$
        \varphi\!\left(2b\,\frac{1+n^2}{2(1-w)b}-1\right)
                       =\varphi\!\left(\frac{n^2+w}{1-w}\right).
$$
合并及共轭得 (2)，复窗按线性延拓。整个推导中没有把 $\mathcal A_{X_q}$ 当成定常系数。特别没有用质量窗直接截断旧的极限数值。

## 普通范数上的必要质量带

设 $D_X$ 不恒为零，给定 $\lambda>0$ 和任意非空开段 $I_0\Subset(0,\infty)$。存在 $\lambda<L<\infty$，使对任意 $\alpha>0$，
$$
 \boxed{\qquad
     \left\|\mathbf1_{\{B_q\in I_0,\ \lambda q\le M\le L q\}}U_q\right\|
                            \gtrsim_{\alpha} q^{-\alpha}/h_X(q)
             \qquad(q\to\infty).
        \qquad}                                                     \tag{3}
$$
这里 $h_X(q)=\sqrt{K_X(1/q)/q}$，与角窗 $h$ 不同。取 $\ell\in I_0$，$w$ 充分靠近一，使 $w/(1-w)>\lambda^2$ 有严格余量，由实解析性及分片在这样的小盒中使 $\mathcal L_X$ 实部严格同号，取非负窗。$\varphi$ 在 $\lambda^2$ 以上起，到 $w/(1-w)$ 最小值前升到一，在大端按 $t/L^2$ 截取。则
$$
                 A_U(\varphi;w)=1+O(L^{-2})
$$
对所有实际切线和所用 $w$ 一致。去掉 $\mu_U$ 时按磁首项直接为一。差用 $|1-\mu_U(e^{-ix})|\le\Lambda^2/2$，对 $n/L$ 上统一的偶光滑窗按余弦时间分片，每片长度 $\le C2^j/L$，用 02 单磁系数 (3) 的短长度上盖，沿该稿 (4) 的证明即得。故 (2) 模有严格正的下界。

最后把 $b_\chi$ 换成宽 $d=q^{-2+2c}$ 的[端点层](layer.md)，取 $0<c<1$ 充分小。因 $\varphi(M^2/q^2)$ 是光滑偶质量窗，02 [端层 (6)][layer]仍适用，换窗代价为任意逆幂。按端层范数 (1)，在 $M\le Lq$ 上仅需 $C_L h_X(q)h_X(q^c)$。选 $c\delta_+<\alpha$ 就给 (3)。这对调和剪切输入 $U_q$ 给普通范数、固定上端，较[单侧斜率 (4)](slope.md)不再带正质量权。尚未消去 $q^{-\alpha}$，也没有给出相反方向的上界。

## 同一外观测量上的质量分布

由 (2)，对于固定的 $X$，若 $\sigma_{-\log q_i}X\to U$，则固定 $w$ 的质量窗因子收敛到 (1) 对应的 $U$ 值。确实用余弦分片使磁输入在固定内长度带逼近，$\mu(-1)$ 强连续且保持该带，$c_U$ 在每个带上的向量代表连续，余项可和；引用 02 [位置读数 (1)][operator]和全自旋首项。可对所有严格内段测试同时取同一条子列。该因子先作为**分布**读，不声称是正测度。仅由 $\varphi$ 消失在 $[w/(1-w),\infty)$，即可得零读数，与斜率稿的质量下端一致。

[face]: ../../20261211-ising-c4-02-entropy/vertex/face.md
[uniform]: ../../20261211-ising-c4-02-entropy/glancing/uniform.md
[fixed]: ../../20261211-ising-c4-02-entropy/front/fixed.md
[layer]: ../../20261211-ising-c4-02-entropy/ray/layer.md
[operator]: ../../20261211-ising-c4-02-entropy/infinite/operator.md
