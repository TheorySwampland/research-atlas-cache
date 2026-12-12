# 实矩与复矩之间的弦差

采用[压缩位置 (1)](wave.md)、07 [全半径预解 (1)–(4)][orbit]、[实矩与复矩 (1)–(4)][moment]、10 [位移差 (1)–(4)][increment]与主端[无穷远源的谱锥估计](../sphere/green.md)的候选输入。取固定实际切线 $X$，$K_X(1)=1$。在去常数空间 $\mathcal H$ 内写
$$
       u_r=A^{1/2}(Q+r^2 A)^{-1}\Lambda_\infty
                          =(T+r^2)^{-1}f,\qquad G(r)=\|u_r\|^2,
       \qquad H(r)=\int_0^r 2s G(s)\,ds .
$$
$P$ 为一根水平轴的动量。下文只用实半径 $r>0$，水平虚移 $0<l<r$，记 $a^2=r^2-l^2$。定义两份读数
$$
       D(r,l)=\|e^{lP}u_r\|^2,\qquad
       D_0(r,l)=\int_0^1 G(\sqrt{a^2+l^2 t^2})\,dt .
$$
下标零是按实半径做的比较。记 $\mathcal N,\mathcal L$ 如 10 的[位移差稿][increment]，$\mathcal L_{\rm real}$ 如 07 的[实矩稿][moment]。

## 同一压缩上的差

设 $\mathcal U=DA^{-1/2}$ 为梯度等距映射，在此式中 $D$ 是真面梯度。记
$$
   S=T+a^2,\qquad
   B=2 S^{-1/2}\mathcal U^* y_1\mathcal U S^{-1/2},\qquad
   h_a=2(\,y_1\mathcal U S^{-1/2}\,)^*\mathcal Uu_a .
$$
中式按型解释。$B$ 自伴且 $\|B\|\le1/a$，由 $2a|y_1|\le a^2+|y|^2$。$a B$ 对应 07 的第一坐标 $T_1$。$h_a$ 是二次向量，定义不要求 $u_a$ 在 $S$ 型域。对 $C^1([-1/a,1/a])$ 函数 $g$ 置
$$
       L_a g=g(0)u_a+S^{-1/2}
                  \left(\frac{g(x)-g(0)}x\right)(B)h_a .
$$
对实分离函数定义实双线性配对 $\tau_a(g\otimes h)=\langle L_a g,L_a h\rangle$，再复双线性延拓。$B$ 保持实结构，$L_a$ 对实函数取实向量。于是
$$
 \boxed{\quad
  D_0(r,l)-D(r,l)=\tau_a(K_l),\qquad
  K_l(x,y)=\cos\theta\cos\varphi
       \left(\frac{\theta-\varphi}{\sin(\theta-\varphi)}
                           -\cos(\theta-\varphi)\right),
       \quad
  \begin{matrix}
     \theta=\arctan(lx),\\
     \varphi=\arctan(ly).
  \end{matrix}
     \quad}                                                        \tag{1}
$$
对角按连续值，$K_l$ 在对角为零，在其余点严格为正。$\tau_a$ 是半正定配对，**尚未得到它对这个逐点非负核的符号**。核本身也不是半正定核，因对角为零而异点严格正。无需把 $\tau_a$ 当成乘积空间上的测度。

准确地，$L_a$ 从 $C^1$ 到 $\mathcal H$ 有界，故 $\tau_a$ 可作用在 $C^1$ 的射影张量积上，包含这里用到的光滑矩形核。确实将核光滑延至稍大矩形并作光滑紧支截断后，取周期 Fourier 展开，系数按任意固定负幂衰减，每个分离项只付两个一次导数；所得配对仅依赖原矩形值。为看后一句，也可按谱区间网格近似 $B$，每个有限谱时 $L_a$ 只取有限个函数值与零处的一阶导数，故 $\tau_a$ 只取相应的值、偏导及混合偏导。由谱演算及一致的 $C^1$ 上盖，在上述绝对收敛的级数中取极限即可。

## 复半圆

令 $g_z(x)=(1-z x)^{-1}$。对实 $|z|<a$，由 07 [预解差 (1)][orbit]与 $S$ 的型定义，
$$
       e^{izP} u_{\sqrt{a^2-z^2}}
                          = L_a g_z
                          =u_a+zS^{-1/2}(1-zB)^{-1} h_a .         \tag{2}
$$
确实左边减 $u_a$ 的差在 $S$ 型域。位置时钟是 $a^2+|y|^2-2zy_1$，故该差经 $S^{1/2}$ 后满足 $(1-zB)w=z h_a$。这和 07 [实矩稿][moment]的实轴展开一致。用谱截断 $\mathbf1_{|P|\le N}$ 乘 (2) 两端，右端在删去两条实射线 $(-\infty,-a]$ 及 $[a,\infty)$ 后全纯，左端同样由 $(T+a^2-z^2)^{-1}f$ 全纯。故可取 $z=\pm i l$，撤截断时右端二次有界且强收敛，左端由闭性即得等式。

取 $z=i l t$，$t\in[-1,1]$。使用真面实结构的复双线性配对，$e^{-ltP}$ 在两槽中给相反的水平位移，故
$$
       \tau_a(g_z\otimes g_z)=G(\sqrt{a^2+l^2t^2}),\qquad
       \tau_a(g_{il}\otimes g_{-il})=D(r,l).
$$
前式在 $[-1,1]$ 上平均，后式取对称部分，所用两核依次为
$$
       \frac{\arctan(lx)-\arctan(ly)}{l(x-y)},\qquad
       \frac{1+l^2xy}{(1+l^2x^2)(1+l^2y^2)} .
$$
相减即 (1)。逐点符号只用 $|u|<\pi$ 时 $u/\sin u\ge1$。

## 与平移差的准确系数

取 $\vartheta=1-1/(2r^2)$，$Y=X_{[r]}$，$r\to\infty$。有
$$
 \boxed{\quad
       r\int_{0}^{1-1/(4r^2)}
          \tau_{\sqrt z}\big(K_{\sqrt{r^2-z}}\big)\,dz
                  =\mathcal L_{\rm real}(X)-
                        \mathcal N_Y(r^2)+o(1).
       \quad}                                                      \tag{3}
$$
积分下端按广义积分。确实 $z=r^2-l^2$，先看 $D$ 项。以 $d\nu_{r,A}=\langle u_r,\mathbf1_{p\in dp}u_r\rangle$ 记径向谱。角平均后有
$$
 \begin{aligned}
     r\int_{\vartheta r}^r 2lD(r,l)\,dl
         &=r^2\int\frac{I_1(2rp)-\vartheta I_1(2\vartheta rp)}p
                                                    d\nu_{r,A}(p)\\
         &=\mathcal N_Y(r^2)+o(1).
 \end{aligned}
$$
首行按非负积分，用 $\partial_l(l I_1(2lp))=2lp I_0(2lp)$。次行使用 07 [实矩 (4)][moment]对 10 的平移差比较，保留其中的主端谱锥输入。不能将 $l=r$ 时 $D$ 自身当成有限量。

对于 $D_0$，变量换成 $z$ 后被积量含前因子 $r$，等于
$$
          \frac{r}{\sqrt{r^2-z}}
            \int_0^{\sqrt{r^2-z}} G(\sqrt{z+t^2})\,dt.
$$
$z\in(0,1)$ 的极限积分由 Tonelli 给
$\int_0^\infty [H(\sqrt{1+t^2})-H(t)]\,dt=\mathcal L_{\rm real}(X)$。
在零端和无穷远均有限，分别用 $H(0+)=0$ 及 $G(t)\le C t^{2\beta-3}$ 在 $t\ge1$。所以上式有可积支配。两项相减证 (3)。

按 10 [位移差 (1)–(3)][increment]及其选择链，完整 C 等价于对每条固定起始切线 $X$ 分别满足
$$
     \limsup_{r\to\infty} r\int_{0}^{1-1/(4r^2)}
         \tau_{\sqrt z}\big(K_{\sqrt{r^2-z}}\big)\,dz
                        \ \ge\ \mathcal L_{\rm real}(X)-\mathcal L(X).
                                                                    \tag{4}
$$
右边没有给定符号。即使 (1) 左端处处非负，也还需比较 $\mathcal L_{\rm real}$ 和 $\mathcal L$ 或直接得到 (4)。此处没有从梯度压缩的正性推出该界。

[orbit]: ../../20261211-ising-c4-07-radial-comparison/exterior/orbit.md
[moment]: ../../20261211-ising-c4-07-radial-comparison/exterior/moment.md
[increment]: ../../20261211-ising-c4-10-replica-coupling/orbit/increment.md
