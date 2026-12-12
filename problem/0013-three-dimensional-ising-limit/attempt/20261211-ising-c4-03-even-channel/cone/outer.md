# 截锥与菱形的外侧磁点差

ising-max-03，Lacia。接[射线零空间 (1)–(5)](ray.md)及[相反荷 (1)–(3)](opposite.md)（`2e9e21df`）。另用 12 [模轨道 (2)][orbit]（Git blob `3c59628e1b1b`）、02 [对易侧 (5)–(6)][outside]（`505ec4e17a77`）、[两侧交叉 (2)–(5)][cubic]（`6609c6232a60`）和所列候选前提。用后者的嵌套轨道正交，不取两曲率同步趋零的展开。固定任一题定实际切线，$K_X(1)=1$。用 $u=(t-x)/\sqrt2,\ v=(t+x)/\sqrt2$，$2ab=k^2+M^2$。

## 一枚外侧磁点

记 $A=Q_+,\ B=Q_-$，均为物理荷。右楔为 $W=\{u<0<v\}$，取实参数 $c,l>0$，
$$
 \begin{aligned}
  C_c&=\{-1/(2c)<u<0,\ v>c y^2/(1+2cu)\},\\
  E_l&=\{0<v<1/(2l),\ u<-l y^2/(1-2lv)\},\\
  D_{c,l}&=C_c\cap E_l .
 \end{aligned}
$$
前两实空间分别为 $e^{icA}G(W)$、$e^{-ilB}G(W)$。最后取开菱形的真实增广代数，**不**设代数交等式。对 $p_\epsilon=(1,-\epsilon,0)\in W'$，以该点实磁波 $w_\epsilon$ 的去窗极限定义
$$
 \begin{aligned}
        \Gamma_O^{\rm out}(\epsilon)
            &=\|\Delta_O^{-1/4}w_\epsilon\|^2,\\
        L_X(c,l;\epsilon)
            &=\Gamma_{C_c}^{\rm out}(\epsilon)
                             -\Gamma_{D_{c,l}}^{\rm out}(\epsilon)\ge0 .
 \end{aligned}
$$
这里 $W'$ 表反楔，$O$ 是原朝向的区域。对 $O=W$，中线向量为 $\eta_\epsilon=e^{-a-\epsilon b}\Phi_X$。对 $C_c$，平方为 $\|e^{-cA}\eta_\epsilon\|^2$。对 $D_{c,l}$ 由楔的去窗极限与逆四分之一幂的图序得到存在，按 02 对易侧稿 (6) 于两窗之差即可。$\epsilon$ 在这里严格为正。

对任意**一个** $c>0$，
$$
 \boxed{\quad
   2\sqrt{L_X(c,l;\epsilon)}
          \ \ge\ D_{2c,1}(X)-C\epsilon^{(1-\beta)/2}
                              -C_\sigma l^{-1+\sigma/2}
          \qquad(0<\epsilon\le1,\ l\ge1).
        \quad}                                                       \tag{1}
$$
$D_{2c,1}$ 是相反荷稿的普通范数，$\beta<\sigma<1$。常数可取为切线一致。因此只要这条切线非固定，就有某个 $l_0<\infty$，使**同一磁点、所有 $l\ge l_0$** 上，
$$
                 \liminf_{\epsilon\downarrow0} L_X(c,l;\epsilon)>0
                                                                    \tag{2}
$$
且下界可取与 $l$ 无关。没有断言两份发散的平方分别有有限极限。

## 嵌套与对偶检验

以 $J$ 表楔的真空模共轭，$J A J=A,\ J B J=B$。对 $w\in G(W)'$ 即楔实空间的辛正交补，令 $\eta=\Delta_W^{-1/4}w$。取实模时 $y$，$x=e^y$，将 12 稿 (2) 对所有对易侧在同一方向取模时间，乘回公共楔酉，权为 $d\gamma(x)=2dx/(\pi(1+x^2))$，$x>0$。在实内积的 $L^2(d\gamma;\mathcal H)$ 中分别记所得轨道为 $\omega_O(\eta)$。由 02 的单侧式，
$$
     \omega_W=\eta,\qquad
     \omega_{C_c}=e^{-c(1-i/x)A}\eta,\qquad
     \omega_{E_l}=e^{-l(1+i x)B}\eta .                              \tag{3}
$$
这些轨道及 $\omega_D$ 对共同输入都是收缩，$D=D_{c,l}$。因此延至 $\operatorname{Fix}J$ 上全部向量，因 $\Delta_W^{-1/4}G(W)'$ 包含该实空间模谱有限的向量。对点波用上述强去窗。

由 $G(W)'\subset G(E_l)'\subset G(D)'$，对任意两个 $J$ 实向量 $\eta,\zeta$，
$$
     (\omega_D(\eta),\omega_W(\zeta)-\omega_{E_l}(\zeta))_{\mathbb R}=0.
$$
确实轨道等距计算用的是两份图投影的差，嵌套的相邻差相互正交。更直接地，对任意 $V\subset U$ 和两个共同输入 $v,w\in V$，有
$(\omega_U(v),\omega_V(w))_{\mathbb R}=(\omega_U(v),\omega_U(w))_{\mathbb R}$。按 12 轨道稿，$c^{-1/4}(1-R_{L,c})v$ 的 Plancherel 变换是固定标量乘该轨道，$L=U,V$，$R_{L,c}=(1+c\Delta_L)^{-1}$。图投影的正交给两槽合计的等式，第二槽换元 $c\mapsto1/c$ 后按共同实输入等于第一槽，故也适用于两枚不同的实输入。详见下段的逐参数核对。

对 $V\subset U$ 写 $\Pi_L(c)$ 为到 $(z,\sqrt c\,\overline{S_L z})$ 的图投影。对 $(v,0)$，$1-\Pi_L(c)$ 给两槽
$$
       (1-R_{L,c})v,\quad -\sqrt c\,\overline{(1-R_{L,1/c})v}.
$$
$(1-\Pi_U(c))(v,0)$ 与 $(\Pi_U(c)-\Pi_V(c))(w,0)$ 正交。取实部按 $c^{-3/2}dc$ 积分，两槽相同，积分由 12 稿中线式有限。取对易侧时使用 $\Delta_{O'}=\Delta_O^{-1}$，统一换模时间符号即可。

另由 $G(C_c)'\subset G(D)'$，
$\|\omega_{C_c}(\eta_\epsilon)-\omega_D(\eta_\epsilon)\|^2=L_X(c,l;\epsilon)$。于是
$$
      2\sqrt{L_X(c,l;\epsilon)}\,\|\zeta\|
        \ge \left|(\omega_{C_c}(\eta_\epsilon),
                            \omega_W(\zeta)-\omega_{E_l}(\zeta))_{\mathbb R}\right|.
$$
在 (3) 中合并 $x$ 与 $-x$，负轴由 $J$ 共轭给出，以下 $d\nu(x)=dx/(\pi(1+x^2))$ 在全实轴。由 $x\mapsto1/x$ 的不变性和 Cauchy 变换
$\int e^{icA/x}d\nu=e^{-cA}$。取 $\zeta=(1-e^{-B})e^{-b}z$，$z$ 任意 $J$ 实单位波，得到
$$
 \begin{split}
  2\sqrt L\ \ge\
    \left\| e^{-b}(1-e^{-B})\left(
       e^{-2cA}\eta_\epsilon
        -\int e^{-l(1-i x)B}e^{-c(1-i/x)A}\eta_\epsilon\,d\nu(x)
                                   \right)\right\| .                \tag{4}
 \end{split}
$$
取上确界时被测向量也是 $J$ 实的。这里故意让反向位移实部大，取出第一项；没有将 $A,B$ 放在联合谱内。

## 积分项的共同上盖

令 $\mathcal V_\sigma$ 为 $(1+b)^{\sigma/2}$ 的图。由射线稿 (1) 的二幂求和，$\eta_\epsilon$ 在 $\mathcal V_\sigma^*$ 中一致有界，且 $e^{-c(1-i/x)A}$ 是该图收缩，因为与 $b$ 强对易。对 $l\ge1$ 有
$$
    \|(1-e^{-B})e^{-l(1+i x)B}e^{-b}\|_{\mathcal H\to\mathcal V_\sigma}
                \le C_\sigma l^{-1+\sigma/2}(1+|x|)^\sigma.        \tag{5}
$$
普通范数为 $O(l^{-1})$。在 $\sqrt b$ 图，先写
$(1-e^{-B})e^{-lB}=l^{-1}f_l(\sqrt{l B})$，其中
$f_l(y)=l(1-e^{-y^2/l})e^{-y^2}$ 为共同 Schwartz 族。对 $a$ 固定，$B=a(Y_-^2+\Lambda_-^2)$，可将 $f_l(\sqrt{l B})$ 看作 $\sqrt{la}\,(Y_-,\Lambda_-)$ 上的共同二维 Schwartz 乘子。其 Fourier 一阶矩及常数由有限阶半范数控制，按射线稿 (3) 的分量相位界，
$$
     \|\sqrt b\, f_l(\sqrt{l B})v\|
                   \le C(\|\sqrt b\,v\|+\sqrt l\|v\|).
$$
再作用 $e^{-i l x B}$ 时，$\sqrt b$ 范数增加至多 $C l |x|\|\sqrt B\,\cdot\,\|$，由 02 内部型 (3) 的二次式和外部一维相位。作用于 $f_l(\sqrt{lB})$ 时 $\sqrt B$ 的代价为 $O(l^{-1/2})$。代入 $v=e^{-b}z$，再乘 $l^{-1}$，得图范数 $C l^{-1/2}(1+|x|)\|z\|$。两份范数用谱 Hölder 即为 (5)。由于 $\sigma<1$，(5) 在 $d\nu$ 下可积。

因此 (4) 中积分项的总代价至多 $C_\sigma l^{-1+\sigma/2}$。首项用[相反荷 (2) 末段](opposite.md#普通输入的误差)的 $\mathcal V^*$ 截断误差，取 $R=\epsilon^{-1/2}$，即得 (1)。

## 固定点和变动区域的区别

在原切线 $X$ 上不动点 $p_1$，只令第二个曲率 $t$ 趋零。记 $Y=\sigma_{\log R} X$，则
$$
       L_X(c,l/R^2;1)=K_X(R)\,L_Y(c,l;R^{-2}).                     \tag{6}
$$
由尺度换元合纵推进，原坐标 $u,v,y$ 换为 $u,v/R^2,y/R$。第一曲率不变，第二曲率放大 $R^2$，点波换出 $g_X(R)$。取一个固定 $c>0$。若沿某个 $t_i\downarrow0$ 对全体实际切线有
$$
            \sup_X\frac{L_X(c,t_i;1)}{K_X(1/\sqrt{t_i})}\to0 ,      \tag{7}
$$
则得到完整 C。确实先取任意固定 $l\ge1$，$R_i=\sqrt{l/t_i}$。对每个 $Y$ 以 $X=\sigma_{-\log R_i}Y$ 代入，分母与 $K_X(R_i)$ 在固定 $l$ 下可比。由 (1)、(6) 得 $D_{2c,1}(Y)\le C_\sigma l^{-1+\sigma/2}$。再送 $l\to\infty$，对所有 $Y$ 用相反荷 (1)。例如一致 $O(t)$ 上盖已足够，因为 $\beta<1$。若 C 失败，则同一 $c$ 的 (7) 左式在所有充分小 $t$ 有严格正下盖，供下盖的 $X$ 可依 $t$ 而变。

**范围**　这是外侧模平方的单向判据，尚未给出 (7)。02 同步曲率稿的一阶式用的是 $c=t\downarrow0$，不能直接在固定正 $c$ 时调用。

[orbit]: ../../20261212-ising-12-scale-flow/cone/orbit.md
[outside]: ../../20261211-ising-c4-02-entropy/isolate/opposite.md
[cubic]: ../../20261211-ising-c4-02-entropy/isolate/cubic.md
