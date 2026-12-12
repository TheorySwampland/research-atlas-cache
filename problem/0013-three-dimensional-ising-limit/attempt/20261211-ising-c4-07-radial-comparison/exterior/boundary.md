# 不要求射线传递的零高度弱局部性

Lacia，ising-07。沿用[二次时钟首态](../ground/strong.md)、t16v [推进配对 (2)](../../20261211-tangent-uniqueness/shell/ground/boost.md)与所列候选输入。用 $X_j\to X$ 表任意收敛的实际切线列，允许固定一枚。记真面物理时间 $P_t=e^{-tA}$，水平平移 $\tau_x$ 的反对称导数 $\partial_i$，自伴推进 $J_i$。上标 $j$ 随所在空间略。取 $r=r_j\downarrow0$，$v_r^x=\tau_x v_r$ 为二次首态的正取向单位向量。设
$$
        h_j^x=q_j v_{r_j}^x,\qquad V_j(f)=\int f(x)h_j^x\,d^2x,
                 \qquad q_j>0 .
$$
只要求某一固定 $\psi\ge0$ 光滑紧支且在原点附近严格正，满足 $\sup_j\|V_j(\psi)\|<\infty$。例如令 $\|V_j(\psi)\|=1$。这里不取 $q_j$ 的幂律。

## 结论

可沿子列在全部光滑紧支面窗上取同一个弱极限 $W$。任一这样的极限满足
$$
 \boxed{\begin{split}
 J_i P_t W(f)&= A P_t W(x_i f)-tP_t W(\partial_i f)
                                  && (t>0),\\
 W(f)&\in L^2(\xi_U)
                                  && (U\text{ 开},\ f\in C_c^\infty(U)).
 \end{split}}                                                         \tag{1}
$$
$W$ 是平移协变、翻号奇的二次空间值分布。此处弱收敛按[移孔稿](../../20261211-tangent-uniqueness/shell/ground/hole.md)，用固定连续有界面柱检验。还未排除 $W=0$。排除及识别另见[时间连续](time.md)和[磁归一](record.md)。

## 两中心与一次位置差

$h_j^x$ 递增且中心化，故 $\langle h_j^x,h_j^z\rangle\ge0$。用 $\psi$ 的有限平移上盖单位方片，继而在整数方格求和得
$$
       \|V_j(f)\|\le\|V_j(|f|)\|
             \le C\sum_{k\in\mathbb Z^2}\sup_{x\in k+[0,1]^2}|f(x)| .
                                                                    \tag{2}
$$
取可数稠密面柱和窗，对角取极限后由 (2) 和柱函数稠密性得到 $W$，允许 Schwartz 窗。平移和水平正交变换可传递给极限，因为转动、平移后的检验柱仍是同种检验，且首态由单重性水平反射及旋转不变。翻号奇性同理。

$t>0$ 时有
$$
 \boxed{\begin{split}
   J_i V_j(f)&=A V_j(x_i f)+D^*H_{j,i}(f),\\
   H_{j,i}(f)(\xi,y)&=\int f(x)(y_i-x_i)D_y h_j^x\,d^2x,\qquad
       \|H_{j,i}(f)\|^2\le C r_j\|V_j(|f|)\|^2,\\
   J_i P_t V_j(f)&=A P_t V_j(x_i f)-tP_t V_j(\partial_i f)+P_t D^*H_{j,i}(f).
 \end{split}}                                                         \tag{3}
$$
前两行无关 $t$。第一行先用推进配对逐 $x$ 计算，最后一项即被定义为二次向量。第二行逐对展开平方，用 $(y_i-x_i)(y_i-z_i)\le (|y-x|^2+|y-z|^2)/2$ 及 $D h_j^x D h_j^z\ge0$。每个位置平方项按本征方程以对方测试，至多为 $r_j\lambda_{r_j}\langle h_j^x,h_j^z\rangle$。最后一行用推进和平移的交换式及水平分部。因为 $D^*D=A$，误差二次范数至多 $C\sqrt{r_j/t}\|V_j(|f|)\|$。

固定 $t>0$，按[物理半群强收敛](../shell/ordinary.md)及谱演算，$P_t,A P_t$ 在切线变动中作用在强收敛测试上仍强收敛。具体地，用原格面柱预测和[锐面 (7)](../../20261211-tangent-uniqueness/fk/sharp.md)传递固定时长，再由半群多项式逼近 $x e^{-tx}$；各切线的极限可作原格对角。检验 $J_i$ 时取推进稿的算子核，由正高度分离的光滑体磁窗乘积构成。旋转微分后仍是有限个同种乘积，其 OS 向量均强收敛，由同一个锐面结果及高矩截断。于是 (3) 以图对偶传到极限，得到 (1) 首行。

## 正高度点

存在光滑二次向量 $u_t^x$ 代表 $P_t W$，并有 $P_su_t^x=u_{t+s}^x$；每个正高度紧段上逐点 $P_t h_j^x\rightharpoonup u_t^x$。说明此处不在零高度逐点取极限。若 $\chi$ 为实偶 Schwartz 窗，其非酉 Fourier 变换在单位球上一，令 $\chi_N(z)=N^2\chi(Nz)$。前向谱锥 $A\ge|\mathbf P|$ 和 (2) 给
$$
       \|\mathbf1_{A\le N}h_j^x\|
         =\|\mathbf1_{A\le N}V_j(\chi_N(x-\cdot))\|\le C N^2
                             \qquad(N\ge1).                           \tag{4}
$$
故 $A$ 及 $\mathbf P$ 的固定次幂作用于 $P_t h_j^x$ 后仍有一致上盖，乘 $1-\widehat\chi_N(\mathbf P)$ 的尾趋零。先固定 $N$ 再撤掉这个平滑即可逐点取弱极限，包括各个导数。极限中 $P_tW(\chi_N(x-\cdot))$ 及其时空导数在每个正高度紧段二次一致 Cauchy，由同一上盖的弱下半连续性。因此它们给出光滑二次向量及所述关系。实际只用 $A$ 的正时间演算和对平移窗求导。

由 (1) 首行，以窄窗趋于点，再用 $J_i$ 闭性，有
$$
             J_i u_t^x=x_i A u_t^x+t\partial_{x_i}u_t^x .
                                                                    \tag{5}
$$
特别这里的点可以是零。没有先把 $W$ 认作自旋场。

## 极限的两端

取 $f\ge0$ 光滑紧支在 $x_1>0$。同[射线稿 (3)](transport.md)设
$$
      b_\theta=\int f(x)u_{x_1\sin\theta}^{(x_1\cos\theta,x_2)}d^2x,
                        \qquad 0<\theta<\pi .
$$
由 (5)，$b'_\theta=-J_1 b_\theta$。只需证明两端弱连续且有界，无须已知幂核。

固定 $\theta$，以 $P_t h_j^x$ 代 $u_t^x$ 得到 $b_{\theta,j}$。据 (4) 及正高度弱收敛，$b_{\theta,j}\rightharpoonup b_\theta$。对任意 $x,z$ 有
$$
          0\le\langle h_j^x,P_t h_j^z\rangle
                      \le\langle h_j^x,h_j^z\rangle .
$$
确实物理半群保持递增类，中间项的负时间导数为 $\langle Dh_j^x,D P_t h_j^z\rangle\ge0$，非负性可用 FKG。故当 $|\cos\theta|\ge1/2$ 时，$\|b_{\theta,j}\|$ 不超过 $\|V_j(f_\theta)\|$，其中 $f_\theta$ 是 $f(x)d^2x$ 经 $(x_1\cos\theta,x_2)$ 推前的密度。由 (2) 得两端一致有界。对任一 $s>0$，$P_s b_\theta$ 在两端分别强趋 $P_s W(f)$ 和 $P_s\mathcal J W(f)$，由正高度表示及水平反射协变。$\mathcal J$ 是第一坐标反射乘复共轭。$P_s$ 值域稠密即得两端弱极限。

将微分方程投到 $J_1$ 的任一有界谱区间，按两端弱极限解方程，再穷尽。于是 $e^{-\pi J_1}W(f)=\mathcal J W(f)$。由[半圈实空间](../../20261211-ising-kac-fold/modular/wedge.md)及 t16v [递增同侧性 (1)、(3)](../../20261211-tangent-uniqueness/shell/ground/cone.md)的变动切线版，$W(f)$ 只读右半面。这里 (3) 对每个 $V_j(f)$ 成立，因为它在递增类闭包，乘子和重采样的测试词可原格对角强传递。其余半面、取交及分片按[射线稿末段](transport.md)，得 (1) 第二行。
