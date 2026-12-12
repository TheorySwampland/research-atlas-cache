# 真空预测的局部能量与三点对称核

**ising-c4-05，条件证明。** 采用[平方标定 (1)](square.md)、[两点核 (1)–(4)](kernel.md)、[分离二阶型 (1)](second.md)、[通量与小窗 (1)](profile.md)及其输入。$A_h^z$ 取以 $(z,h/2)$ 为心半径 $h/16$ 内的**三维径向**光滑非负概率窗，磁读数除以 $g(h)$。记 $Y=|x-y|$，并在本页以 $\delta_i$ 代替 $d(i)$ 表[平方稿](square.md)的标定，避免与长度混淆。$U(f,t)=E[T(f,t)\mid\xi]$，$T(f,t)=\int f(x)T_{33}(x,t)d^2x$。

若 $z$ 离光滑紧支实面权 $f,g$ 的支撑均有正距，则有逐点、双线性、正半定的连续函数
$$
  \boxed{\begin{aligned}
    V_z(f,g)&=\lim_{h\downarrow0}\delta_h
                \langle L_f u_{A_h^z},L_g u_{A_h^z}\rangle\\
            &=\lim_{t,s\downarrow0} e_z(T(f,t),T(g,s)).
  \end{aligned}}                                                    \tag{1}
$$
若 $f,g$ 还互相分离，则存在关于三点**全对称**的有号核 $N$ 使
$$
 \begin{split}
      \int a(z)V_z(f,g)d^2z
           &=-\iiint a(z)f(x)g(y)N(x,y,z)\,d^2x\,d^2y\,d^2z ,\\
      |N(x,y,z)|&\le C (|x-y||y-z||z-x|)^{-3}.
 \end{split}                     \tag{2}
$$
$a$ 同样光滑紧支并与两权分离。由[真空远面稿 (9)](../../20261211-ising-c4-03-even-channel/plane/vacuum.md)，(2) 首行左侧亦等于 $\lim_{t,s\downarrow0}\langle U(f,t),L_a U(g,s)\rangle$。本页不主张 $N\ge0$。

## 标定极限

对于 $z$ 遍历避开两权支撑的紧集，按[通量与小窗 (2)](profile.md)及守恒积分，
$$
   \|\Gamma_\xi(A_h^z,T(f,t))+L_f u_{A_h^z}\|_2
                         \le C h^{3/2} t^\kappa ,\qquad
   \|L_f u_{A_h^z}\|_2\le C h^{3/2}.
$$
因 $\delta_h\asymp h^{-3}$，(1) 首行的有限 $h$ 量可换成 $\delta_h E[\Gamma_\xi(A_h^z,T(f,t))\Gamma_\xi(A_h^z,T(g,s))]$，费用 $O(t^\kappa+s^\kappa)$。固定 $t,s$ 时后者趋向 (1) 次行的密度，按平方标定收敛在所述紧集一致。$t,s\downarrow0$ 的一致 Cauchy 及连续性随之成立。对 $z$ 积分并用[法向稿 (1)](normal.md)即得上述真空关系。

## 三端有限标记

令 $A=A_i^x,B=A_j^y,C=A_h^z$，写
$$
  N_{i,j,h}(x,y,z)=\delta_i\delta_j\delta_h E\left[
       2\Gamma_\xi(A,B)\Gamma_\xi(B,C)\Gamma_\xi(C,A)
                              -\kappa_\xi(A,B,C)^2\right].         \tag{3}
$$
在三个宽度分别远小于相应分离距离时，(2) 末行的界对 (3) 一致成立，包括分别上盖两项。若 $i,j\ll\min(Y,|x-z|,h)$，$h\ll|x-z|$，允许 $y,z$ 水平靠近，此时将上盖中的 $|y-z|$ 换成 $|y-z|\vee h$，同时要求 $j$ 充分小而保留两窗的竖直间隙。

说明上盖。先在原格取最近一对的间距 $r$、最大间距 $R$，设前者为 $x,y$。若 $r\ll R$，在 $x,y$ 的小固定倍 $r$ 内和 $z$ 的小固定倍 $R$ 内将各磁端投至半盒侧顶面，振幅依次记为 $U,V,W$。将前两组作为一组再传到尺度 $cR$，付出 $D\asymp b_x(Kr,cR)$，$b$ 是[随机测度稿 (4)](measure.md)的两清洁站协方差，$K$ 大、$c$ 小固定。则
$$
    |\kappa_\xi(A,B,C)|\lesssim UVWD,\qquad
    \Gamma_\xi(A,B)\Gamma_\xi(B,C)\Gamma_\xi(C,A)
                             \lesssim U^2 V^2 W^2 D^2.              \tag{4}
$$
确实给定三处侧顶记录后可将三份中心化自旋替换掉。$A,B$ 两端中心化预测的积与 $C$ 端配对，再用[任意图样相对影响 (1)](../oscillation.md)给出 $D$。二点各自按两端法，跨越 $R$ 时在近端一侧再付 $D$。

$D$ 可换成只读 $K' r$ 外、$c' R$ 内底面的量，代价为固定倍。先由[贴壁 (1)](../wall.md)用半径固定倍 $c R$ 的侧顶振幅替换，故可把更远处填成固定图样。再在这个底面下按[外点灵敏度 (7)](../second.md)用较低站上方固定倍高度的壁对较高站的振幅替换，消去内端底面。其余 $U,V,W$ 各只读各自小片。因此用相对混合与真实平方，(4) 的共同平方上盖期望至多
$$
         C(i/r)^3(j/r)^3(h/R)^3(r/R)^3 .
$$
若三距可比，直接在三个小半盒取振幅，$D$ 用一代替。若某一窗的高度与最近距离已可比，只须在其正高度清洁小壳先取有界预测，省去对应的常数量级振幅。例如 $|y-z|\lesssim h\ll|x-z|$ 时用 $r=h$，在 $y$ 处取足够小倍 $h$ 的半盒以避开 $C$，在 $z$ 处只作清洁壳替换。此证明用 $\delta_i\asymp i^{-3}$，$i$ 若超出小尺度范围，可直接对固定 $i$ 再换元，或用下文的标定 $\delta_i^*$。最终比值一律只在 $i,j,h\downarrow0$ 时取极限。按[两点核稿](kernel.md)相同方法传到连续场。

## 两种取极限的顺序

在每个互异三点紧集上，
$$
      c(x,y,z)=\lim_{i,j,h\downarrow0}
        \frac{\kappa_\xi(A_i^x,A_j^y,A_h^z)}{w_i(x)w_j(y)w_h(z)}
$$
存在，一致有界且 Hölder 连续，$w$ 是[两点核稿 (1)](kernel.md)的参考分母。为对一个端取极限，先在另两端作各自固定比例半盒预测，并中心化再除以各自参考分母，上确界在相应紧集统一。给定整面后两端的乘积是有界外测量，应用[单梯度 (2)](rank.md)即可。依次对各端比较给联合收敛。按随机测度的局部弱收敛及高阶矩，(3) 在互异点的任何紧集上弱收敛到
$$
    N(x,y,z)\,d^2x\,d^2y\,d^2z
     = E\big[(2k(x,y)k(y,z)k(z,x)-c(x,y,z)^2)
                               M(dx)M(dy)M(dz)\big].               \tag{5}
$$
由 (4) 及其积分上盖右端有密度。三端的次序可任取。先送 $i,j$ 到零，负的 (3) 对 $f(x)g(y)$ 的积分按[分离二阶型 (1)](second.md)正是 (1) 首行的有限 $h$ 表达式。再对 $z$ 积分、送 $h$ 到零，得 (2)。

以下需要对不同尺度用统一标定时，可以直接以 ising-c4-03 [无参考窗单位 (4)–(5)](../../20261211-ising-c4-03-even-channel/plane/energy.md)的 $\delta_i^*=1/B_X^\circ(A_i,A_i)$ 换掉 $\delta_i$。有 $\delta_i^*\asymp i^{-3}$ 对所有 $i$ 一致，$\delta_i^*/\delta_i\to1$，不改变任何极限。
