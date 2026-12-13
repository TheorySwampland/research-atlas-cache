# 退楔上的两份精确代表与正时间磨光

ising-max-03，Lacia。用[退楔 (1)](retreat.md)（`6de018b4`）、[纵位 (4)](reach.md)、t16w [两岸测试](../../20261211-conformal-locality/shellflux/packet.md#两个半平面内的构造)、[正锥连续性](../../20261211-conformal-locality/marginal/positive.md)及各自候选输入。只须能量、真荷谱紧时不要求推进的解析向量。下文也容许固定有限份的空间张量积和总平移。

## 同时截断

$M_R,M_L$ 是同一真空 Hilbert 空间的标准代数，$M_R'\subset M_L$。实例为纵向各放宽 $T$ 的两楔，其余几何方向不变。若 $x=A\Omega,y=B\Omega$，$A\in M_R,B\in M_L$，则存在
$$
     x'=A'\Omega=B'\Omega,\quad A'\in M_R,\quad B'\in M_L,\qquad
      \|A'\|\le\|A\|,\quad\|B'\|\le\|B\|,\qquad
   \boxed{\quad \|x'-y\|^2\le(\|x\|+\|y\|)\|x-y\| .\quad}          \tag{1}
$$
这一步允许两侧退量不同，只需上述包含关系。

取 $N=M_R'$。记 $x,y$ 在 $N$ 上的正泛函为 $\psi,\phi$，令 $\chi=\psi+(\phi-\psi)_+$，其中正部按正规 Hermitian 泛函的 Jordan 分解。因此 $\psi,\phi\le\chi$，$\|\chi-\psi\|\le\|\phi-\psi\|$。用 $N$ 的标准锥写 $w_\chi,w_\psi$。由 $\psi\le\chi$，在 $N'$ 上也有两正代表的同序，因两者均被 $J_N$ 固定。于是 $X'w_\chi\mapsto X'w_\psi$ 是收缩，闭包后在正交补补零得 $D\in N$。同理由 $\phi\le\chi$，从 $Xw_\chi\mapsto Xy$ 得 $C'\in N'$ 收缩。令 $x'=Dy=C'w_\psi$。它在 $N$ 的态受 $\psi\le\|A\|^2\omega$ 支配，故 $X\Omega\mapsto Xx'$ 给 $A'\in N'$，$B'=DB\in M_L$。最后
$\|x'-y\|\le\|w_\chi-w_\psi\|\le\sqrt{\|\chi-\psi\|}$，得 (1)。

## 同一正谱窗的两岸

若 $z=[z_i]$ 能从两份退楔分别以一致有界制备任意逼近，则可由 (1) 先换成精确相同的两腿。还可使这两份算子关于 $a_i,b_i$ 的共轭导数有所有固定阶共同上盖，而 $z$ 本身只需能量谱紧。若另有真 $V_i$ 谱紧，可同时要求近似真空腿有 $V_i$ 一阶图上盖。这里 $V_i$ 是一个或多个中心的真实距离平方荷。上盖可依赖目标精度，不依赖指标。

取 $0<\nu<1/2$，
$$
           F(z)=\exp(-z^\nu e^{-z^{-\nu}}),\qquad F(0)=1 .
$$
其上、下半面边值分别为 Schwartz 函数，在正轴完全一致，见两岸测试稿。由半面闭合两份逆 Fourier 核各自支于一个半轴，且所有导数均可积。对正生成元 $D=a_i,b_i,V_i$，用
$F(tD)$（$t>0$）作用真空腿时，分别选择保持该侧楔的共轭参数方向，按同一个 $D$ 的两份 Fourier 表示作有界弱积分。对 $a_i$ 右楔用负参数，$b_i,V_i$ 右楔用正参数，左边相反。对 $V_i$ 在退楔上仍成立，因为与纵移对易。输出真空腿逐项仍相同。对物理平移，用核的 $L^1$ 导数界直接得算子范数导数上盖。无须用共同的实时间卷积把一个楔推出另一个允许的范围。

先作 $V_i$ 磨光（若需要），再作 $a_i,b_i$ 磨光，尺度依次选小。普通误差由原波相应谱紧性、正谱上乘子模至多一及 (1) 控制。真 $V_i$ 的一阶图经过 $F(t a_i)$ 后仍受控。确实 $\cos(s\sqrt{a_i})$ 在 $\sqrt{V_i}$ 上有统一有限速度，由 $\Gamma_{a_i}(V_i)=2V_i$ 和[内调和稿 (2)](twin.md)的证明。按宽 $1+C|s|$ 的长度格，余弦矩阵只含固定条对角线，每格输出的 $1+V_i$ 权至多是输入权的 $C'(1+s^2)$ 倍。积分偶 Schwartz 窗 $F(t r^2)$ 的 Fourier 核即可。$b_i$ 与 $V_i$ 本来对易。

## 分腿前后可用的图

若 $z_i$ 本来有 $H_i$ 图紧性，$H_i=H_{g_i}$ 是非负真荷，$|g_i'|^2\le C g_i$，且 $H_i\le C V_i$，上述 $V_i$ 可换成 $H_i$。这里图紧性指向量与该荷作用的像都在相应谱紧部分，特别 $H_i z_i$ 在 $a_i,b_i$ 上谱紧。此时两腿逼近可取在 $H_i$ 图中。先对普通误差使用固定的 $F(t H_i)$，因为 $H_i F(tH_i)$ 有界；再用
$$
       \|[H_i,F(d a_i)]u\|
               \le C(\sqrt d\,\|\sqrt{H_i}u\|+d\|u\|).             \tag{2}
$$
说明常数趋零的理由。在 $\sqrt H_i$ 谱表示，$C(s)=\cos(s\sqrt a_i)$ 的带宽为 $O(|s|)$。故 $[\sqrt H_i,C(s)]$ 及两次交换子的范数分别至多 $C|s|,Cs^2$，由 02 [带宽差分 (4)](../../20261211-ising-c4-02-entropy/front/velocity.md)的 Bernstein 证明。展开 $[H_i,C(s)]$，以 $F(d r^2)$ 的 Fourier 核积分得 (2)。单次磨光后的 $H_i$ 像谱紧可在 $F(tH_i)$ 与 $H_iF(tH_i)$ 有界演算上传递。随后撤小 $d$ 给所需图逼近。此页不自动断言分腿后的真二次荷有该紧性。
