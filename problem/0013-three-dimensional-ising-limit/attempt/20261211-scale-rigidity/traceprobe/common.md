# 法向通量对易子在真面共同代数上的作用

沿用[预测单腿](prediction.md)、[磁标记](aperture.md)、[二次权](bracket.md)及所引候选前提。另用 [03 共同链式公式 (1)、(5)](../../20261211-ising-c4-03-even-channel/plane/joint.md)、[05 交换式 (2)](../../20261211-ising-c4-05/energy/second.md)及 [t13t 边界通量 (6)–(8)](../../20261211-conformal-locality/choice/comparison/flux.md)。固定一条实际切线。以下 $\mathcal D$ 为有界正高度紧支读数的面预测的实线性域，实内积为 $E[uv]$。$\mathcal C$ 为有限个 $u_F\in\mathcal D$ 与 $\xi(\phi)$ 的有界光滑函数，一至三阶偏导有界，面窗 $\phi$ 实光滑紧支。$\mathcal C$ 是二次空间的稠密代数，包含 $\mathcal D$。

## 作用公式

先取 $f,g$ 光滑紧支，另允许 $f$ 紧支、$g$ 为仿射函数。记
$$
 \begin{split}
 v&=g\nabla f-f\nabla g,\qquad
 a(y,z)=g(y)f(z)-f(y)g(z),\\
 W(y,z)&=a(y,z)-v(y)\cdot(z-y),\\
 R(v)&=\mathcal R_1(v_1)+\mathcal R_2(v_2),\qquad
 B_v\phi=-\operatorname{div}(v\phi).
 \end{split}
$$
特别 $W(y,z)+W(z,y)=(v(y)-v(z))\cdot(y-z)$，而 $W$ 本身在对角有二次零点。用[预测单腿 (2)](prediction.md)的 $Z_W$、[磁速度 (5)–(6)](velocity.md) 的 $J$，规定
$$
 \boxed{\begin{aligned}
       \mathcal D_{f,g} u_F &= R(v)u_F+2Z_W(F),\\
       \mathcal D_{f,g}\xi(\phi)&=\xi(B_v\phi)+J(\phi(y)W(y,z)).
 \end{aligned}}                                                    \tag{1}
$$
在 $\mathcal C$ 中按链式法则使用这两行。则所得 $\mathcal D_{f,g}$ 是与表示无关、可闭、反对称的导子。原始磁窗也在闭包域内。对一切 $u_F,u_G\in\mathcal D$ 有
$$
 \boxed{\quad
     \langle\mathcal D_{f,g}u_F,u_G\rangle
          =\langle L_f u_F,L_g u_G\rangle-
                        \langle L_g u_F,L_f u_G\rangle .
 \quad}                                                            \tag{2}
$$
故 $[L_g,L_f]$ 在此预测域上的弱形式有真实的二次空间代表，且能按 (1) 一并延至上述代数。

(1)–(2) 还适用于 $f$ 为二次以下多项式、$g$ 仿射。特别令 $q(z)=|z|^2/2$，$Q=L_q$，$A=L_1$，$B_i=L_{z_i}$。相应的弱对易子和其闭包在原始磁窗的作用为
$$
 \boxed{\begin{aligned}
   [A,Q]&\ \leadsto\ \mathsf D=\mathcal D_{q,1},
     &\mathsf D\xi(\phi)&=\xi(B_x\phi)+V(\phi),\\
   2[B_i,Q]&\ \leadsto\ \mathsf K_i=2\mathcal D_{q,z_i},
     &\mathsf K_i\xi(\phi)&=\xi(B_{v_i}\phi)+2V(x_i\phi),\\
   v_i(x)&=2x_i x-|x|^2 e_i .
 \end{aligned}}                                                    \tag{3}
$$
这正是 [t13v 单窗符号稿 (3) 前](../../20261211-ising-kac-fold/generator/commutator.md) 的两个导子在磁窗上的取值。这里的消去已经包含每一枚预测的修正 $2Z_W(F)$。尤其 $\mathsf D$ 与 [t13t 的 $D=R(x)$](../../20261211-conformal-locality/choice/comparison/generator.md) 要分开。

## 二次向量与链式作用

关于 $W$ 的无穷远先作说明。$f,g$ 紧支时显然满足[预测单腿](prediction.md)的权上盖。若 $g$ 仿射，则
$$
               W(y,z)=g(y)[f(z)-f(y)-\nabla f(y)\cdot(z-y)] .        \tag{4}
$$
在 $y\in E_s$ 处可取上盖常数 $C s$。因此 $Z$ 的远尾按该稿 (1) 之两档乘 $s$，仍绝对可和，因为 $p>1$。在 $J$ 中 $y$ 只取固定紧片。其余按[磁速度 (6)](velocity.md) 的分片证明，权的 $z$ 导数在 $r$ 单位、除以 $r^2$ 后至所需有限阶均有统一上盖。在小 $r$ 用 Taylor 公式，在大 $r$ 处用 $f$ 紧支。每个二幂档对应的 $J$ 按该稿取强极限。所用权只要在终端作有限个大截断，均允许先用分离的光滑张量和逼近。

对任何 $\Psi\in\mathcal C$，令 $\Psi_i,\Psi_j$ 分别指对预测和原始磁坐标的偏导。按 [03 两端稿 (4)](../../20261211-ising-c4-03-even-channel/plane/chain.md) 保留单端式，用该稿符号 $\mathscr C$，
$$
 \begin{aligned}
 E[\mathscr C(2W)\Psi]
     ={}& E\sum_i\Psi_i\,2 Z_W(F_i)
             +E\sum_j\Psi_j\,J(\phi_j(y)W(y,z)).
 \end{aligned}                                                     \tag{5}
$$
此处左边先作对称的大截断与对角截断再取极限。确实固定分离几何时，单端的平方标记 $d_2(h)$ 就是 $Z$ 所用者；一次标记 $d_1(h)\sim g(h)/h$ 是 $J$ 所用系数的一半，见[磁标记 (3)–(6)](aperture.md)。固定几何内先逐项取极限，再依上述绝对可和的二次范数上盖去截断。若要同时在两端取半径 $R$ 的截断，可用 $\chi_0(y/R)\chi_0(z/R)$，$\chi_0$ 紧支且近零为一。在有贡献的档 $r\lesssim R$，所以所需导数上盖仍一致。可沿二幂半径去对角，距离档的尾部正是这种对称光滑截断。

因为 $\mathscr C$ 在分离处对称，(5) 左侧就是 $E[\mathscr C(W+W^{\mathsf T})\Psi]$。此时 $v$ 紧支，用 [03 共同链式公式 (1)](../../20261211-ising-c4-03-even-channel/plane/joint.md)，得到 $E[\mathcal D_{f,g}\Psi]=0$。对乘积使用这条公式给反对称性。若表达式在原面律下为零，其导数与稠密代数正交，也为零。因此定义与表示无关，算子可闭。用 $\sin(\epsilon\xi(\phi))/\epsilon$ 逼近磁坐标，得到闭包的第二行。这里尚未用到弱对易子。

## 仿射第二权

令 $g(z)=b+\ell\cdot z$，$f$ 光滑紧支。先让 $F,G$ 对法向平移及刚体旋转可微，导数仍为有界正高度紧支读数。这里可用支撑于恒等元附近的光滑紧支密度，在欧氏刚体运动群上平均任意有界磁柱函数，取足够小邻域保留全部分离。导数落在平均核上，多次导数仍有界。这些平均给出的面预测稠密，且任一给定的 $u_F$ 可在同类支持上这样逼近。记
$$
          M_f(F,G)=\int f(z)E[T_{33}(z,0)F\,\theta G]\,d^2z .
$$
正高度壳及两侧分隔给
$$
 M_f(F,G)=\lim_{t\downarrow0}E[U(f,t)u_Fu_G]-
                                   \langle L_f u_F,u_G\rangle,
 \qquad U(f,t)=E[T(f,t)\mid\xi].                                   \tag{6}
$$
确实先将应力放在高度 $t$，上半侧的条件协方差极限为 $-L_f u_F$。刚体速度 $(V_\parallel,V_3)=(-t\ell,g(z))$ 对应读数位置导数 $-L_g$，按 [t13t 通量末节](../../20261211-conformal-locality/choice/comparison/flux.md#常向量与刚体运动)。以下以 $F_g$ 表这个导数的**负值**，于是 $u_{F_g}=L_g u_F$。同样定义 $G_g$。

对 $M_f$ 中的应力插入连同其两条单位法向作此刚体运动。移回 $F,\theta G$ 产生 $F_g,-\theta G_g$，第二个负号来自面反射改变法向运动的方向。另一方面在应力处直接微分，方向项给 $-2\ell_a T_{3a}$，高度项给 $g\partial_3 T_{33}$，按守恒水平分部积分后权为 $\nabla(fg)-2 f\ell=v$。所以
$$
 \begin{split}
     M_f(F_g,G)-M_f(F,G_g)
        &= \sum_a\int v_a(z) E[T_{3a}(z,0)F\,\theta G]\,d^2z\\
        &=\tfrac12\big(\langle R(v)u_F,u_G\rangle-
                              \langle u_F,R(v)u_G\rangle\big).
 \end{split}                                                       \tag{7}
$$
末行是 [t13t 通量 (7)](../../20261211-conformal-locality/choice/comparison/flux.md)。微分始终只在分离支撑上。

将 (6) 用在 (7) 左侧，两个 $L_f$ 项给 (2) 右侧，其余为
$$
          I_t=E[U(f,t)(u_G L_g u_F-u_F L_g u_G)] .
$$
需要以下极限，
$$
      \lim_{t\downarrow0} I_t
       =-\langle Z_W(F),u_G\rangle+\langle u_F,Z_W(G)\rangle .       \tag{8}
$$
先对 $g$ 取光滑大截断。固定 $t>0$ 时用 [05 链式法则 (1)](../../20261211-ising-c4-05/energy/chain.md) 得
$$
 I_t=\lim_{h\downarrow0}d_2(h)\int g(y)
 E\left[
      \Gamma_\xi(A_h^y,T(f,t))
            \big(u_G\Gamma_\xi(A_h^y,F)-u_F\Gamma_\xi(A_h^y,G)\big)
    \right] d^2y .
$$
两项含 $U$ 本身的交叉能量相消。要用 (4)，需从 $f(z)$ 减去 $f(y)+\nabla f(y)\cdot(z-y)$。这里可以在每个 $h\ll t$、每个 $y$ 就减去。这一步的具体理由如下。

取任一仿射权 $l(z)$。对一切支在高度严格小于 $t$ 的局部读数 $H$，按 [05 真空消去节](../../20261211-ising-c4-05/energy/trace.md#减去仿射项) 的刚体 Ward，水平截断下 $\int l(z)E[T_{33}(z,t)H]d^2z\to0$。可将零层平移到低于 $t$ 且高于 $H$ 的平面，在上方升起平移或旋转速度；旋转中额外的常权切向通量亦为零。故 $\Gamma_\xi(A_h^y,T(l,t))$ 与任意有界局部面测试的配对为零。第二项需将该测试乘 $u_{A_h^y}$。也可直接用 $A_h^y$ 换成其反射 $\theta A_h^y$，给定面后两侧独立，使这项成为同样的刚体 Ward。两项只用 $A_h^y$ 的分离有界壳代表。另一方面该仿射积分确实有二次极限，在 $y$ 的远环 $r\gg 1+t$，按 [05 通量投影 (1)](../../20261211-ising-c4-05/energy/profile.md) 的范数界，费用至多 $C_{y,l}(h/r)^{3/2}$。故整个仿射协方差在二次中为零，可乘上述并不局部的有界面函数。

于是用 (4) 替换，先截取有界的 $y$ 范围。固定 $t$ 时将 $|z-y|\lesssim t$ 合成一份光滑权，由[预测单腿 (1)](prediction.md) 竖直分离的版本，按 $r\asymp t$ 计费。其余距离档用同式的通常版本。在 $y\in E_s$ 处右侧额外乘 $C s$，总尾一致可和；同时截在 $y$ 的任意子集不增加估计。故 $g$ 的截断可以去掉，左端用 $L_g$ 的强收敛，右端 $t\downarrow0$ 时最内档与任意小对角邻域的费用趋零。按[预测单腿 (2)](prediction.md)即得 (8)。

联立 (6)–(8)，得 (2) 右侧是 $\mathcal D_{f,g}$ 两矩阵元的半差，按反对称性正是左侧。推广到一般 $F,G$ 时不须估计导数逼近。先固定可微的 $G$，再固定一般 $F$，依次用稠密逼近。每一步把 $\mathcal D_{f,g}$ 用反对称性移到固定端。$L_g,L_f$ 的像在上确界一致、支持几何固定的逼近下范数一致有界，按对称性及 $\mathcal D$ 的稠密性弱收敛到各自的值。这就证明仿射第二权的 (2)。

## 两权均紧支

若 $v$ 是任意紧支速度，可用有限对紧支第一权及仿射第二权使各自的速度之和为 $v$。具体地取
$$
                (x\cdot v/2,1),\qquad (-v_i/2,x_i),\quad i=1,2 .
$$
因此对原来的两枚紧支权只需检查有限线性组合满足 $\sum v=0$ 时的 (2)。令 $a=\sum a(y,z)$ 表相应总权。它即 $\sum W$，是反对称的。对两个分离紧片上的截断，用 [03 两端稿 (5) 后的第二次分部积分](../../20261211-ising-c4-03-even-channel/plane/chain.md) 单独取 $Z_a(F)$ 与 $u_G$ 配对，得
$$
     E\iint a(y,z) k(y,z)
         [u_G c_F(y,z)+D_yF\,D_zG]\,M_2(dy)M_2(dz).
$$
在分离处对称截断求和，$c_F$ 对称，首项恰消。第二项乘二后交换变量取半差，就是
$$
      -E\iint a(y,z) k(y,z)
           [D_zF D_yG-D_zG D_yF]\,M_2(dy)M_2(dz).
$$
先在固定紧集去对角，左侧向量按[预测单腿 (1)](prediction.md)去截断，右侧由 [05 交换式 (2)](../../20261211-ising-c4-05/energy/second.md) 等于相应矩阵元总和。此处两端都截取同一 $\chi_0(\cdot/R)$，即给各个 $f,g$ 都乘该截断，合权仍恰为 $a(y,z)\chi_0(y/R)\chi_0(z/R)$。将 $R\to\infty$ 用 (5) 后的尾界及仿射通量收敛。完成 (2)。

## 二次第一权

把二次以下多项式 $f$ 换成 $f\chi_0(\cdot/R)$，$g$ 仍仿射。随 $R\to\infty$，一切二阶导数一致有界，(4) 在 $E_s$ 上仍可用上盖 $C s$，故 $Z_W$ 收敛。$J$ 中 $y$ 限于紧片，$r$ 单位的各阶导数上盖在 $r\asymp R$ 由光滑截断直接给出，$r\gg R$ 时只剩仿射尾。按距离档的二次可和性给收敛。$L_f,R(v)$ 按[二次权 (3)](bracket.md) 的同一远环证明收敛，后者只需同一证明换成通量的切向分量，因为守恒与带权偶块适用于所有分量。权和一阶导数在远环分别至多 $C r^2,C r$，可用 $C_F r^{1-p}$ 求和。故 (1) 在整个共同代数上强收敛，链式法则及反对称性保留，(2) 也成立。由 (4)，$f=q$ 时 $W=g(y)|z-y|^2/2$，这就给 (3)。

对于 $g=1$，若 $u_F\in\mathcal D$ 且 $A u_F\in\mathcal D$，(2) 还给
$$
      L_f u_F\in\operatorname{Dom} A,\qquad
           A L_f u_F=L_f A u_F+\mathcal D_{f,1}u_F .                \tag{9}
$$
确实 $\mathcal D$ 是 $A$ 的算子核，见 [05 链式法则](../../20261211-ising-c4-05/energy/chain.md#从真空配对到生成元域)。将 (2) 的末项以对称性移到 $A u_F$ 上即可。特别正高度磁点、磁窗及其位置导数可用同一固定分离壳的有界代表，满足这里的域条件。对 $g=x_i$ 的情形没有自动把 $L_f u_F$ 放入 $B_i$ 的闭包域。(3) 没有证两个导子的二次弱对易关系。
