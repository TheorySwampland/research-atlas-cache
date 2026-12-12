# 带两个面权的熵耗散和转动公式

**ising-05，条件证明。** 用[联合入域 (1)](domain.md)、07 [分离配对与全平面消去 (2)–(4)](../../20261211-ising-c4-07-radial-comparison/shell/mark.md)、[闭型与散度 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/shell/form.md)、[全平面尾 (1)](../../20261211-ising-c4-07-radial-comparison/shell/tail.md)及本端[真面能量](../energy/README.md)的条件输入。在任一实际切线上工作。两个面权分别检验标记位置和给定面发生法向变化的位置。总耗散见 07 [严格熵 (1)](../../20261211-ising-c4-07-radial-comparison/shell/entropy.md)。

## 记号和结论

固定正高度的两枚非负非零磁平均 $U,W$ 和任一有界正高度紧支实读数 $F$。记
$$
  u=b_U,\quad w=b_W,\quad v=b_F,\quad r=v/u,\quad
  a_F=\Phi'(r),\quad a_U=\Phi(r)-r\Phi'(r).
$$
$\Phi$ 在比值的紧值域附近为 $C^2$ 凸函数，$B_\Phi(b,a)=\Phi(b)-\Phi(a)-(b-a)\Phi'(a)$。$L_q=-\mathcal R_3(q)$，$\delta=D^*$。对两份光滑紧支面权 $p,q$ 令
$$
 \begin{aligned}
     \mathcal I(p,q)=\sum_{J=U,F}\big[
          \langle\delta(p a_J w), L_q u_J\rangle
          -\langle\delta(p a_J b_J), L_q u_W\rangle\big].
 \end{aligned}
$$
这里 $u_J=E[J\mid\xi]$ 仍是预测，$u=b_U$ 是梯度。上式有定义，因为所有 $\delta$ 的输入都在联合闭型域，使用有界代数乘法及 $u$ 的严格正下盖。设
$$
 \begin{aligned}
   \Sigma(y,z)&= w_y u_y\Phi''(r_y)|D_z r_y|^2
                       +2 k(y,z) w_y u_z B_\Phi(r_z,r_y),\\
   J(y,z)&=k(y,z)\big[w_z u_y\Phi(r_y)-w_y u_z\Phi(r_z)\big].
 \end{aligned}
$$
则 $\Sigma\ge0$，$J$ 反对称，且
$$
 \boxed{\begin{aligned}
     \mathcal I(p,q)
       &=E\iint\big[p_y q_z \Sigma(y,z)
                      +(p_y q_z-p_z q_y) J(y,z)\big] M(dy)M(dz),\\
     \mathcal I(p,q)+\mathcal I(q,p)
       &= E\iint p_y q_z[\Sigma(y,z)+\Sigma(z,y)] M(dy)M(dz).
 \end{aligned}}                                                      \tag{1}
$$
尤其后一行是对称的正测度配对，$p,q\ge0$ 时非负。它在对角无质量。$p=q$ 时反对称项为零，$p$ 有号时不主张总量非负。第一行亦允许 $p$ 仍紧支、$q$ 是任意仿射函数。此时若读数是可作刚体微分的磁柱，$\mathcal I(p,q)$ 正是下面局部熵的导数。

## 两项配对

对任意联合测试 $a(y,\xi)$，有
$$
 \begin{aligned}
 &\langle\delta(a w),L_q u_J\rangle
       -\langle\delta(a b_J),L_q u_W\rangle\\
 &\quad=E\iint q_z (D_z a_y)
                      [w_y c_J(y,z)-b_J(y)c_W(y,z)] M(dy)M(dz)\\
 &\qquad + E\iint k(y,z)(a_y q_z-a_z q_y)
                     [b_J(y)w_z-w_y b_J(z)] M(dy)M(dz).
 \end{aligned}                                                       \tag{2}
$$
先对 $a=f(y)a_0(\xi)$ 用 07 带记录稿的 (3) 与交换 $J,W$ 的同式相减。两位置可相交，因为该稿 (4) 的对角消去直接适用，$H$ 在该步骤只是其中一枚固定读数，换成 $W$ 后梯度保留。$\delta(a w)=a_0 L_f u_W-M_f(a_0,W)$ 由链式法则。

现在 $a$ 允许是有界联合型域元素，支在一片固定紧集内。先取型逼近并用光滑截断保证函数值一致有界，可在联合二次空间中取逐点子列；再乘一份确定的紧截断。各乘积沿子列在型内收敛。记录微分用普通乘法和有界支配，跳差借分离处两边际的绝对连续性及各个固定函数的跳能作支配。于是左侧用 $\delta$ 的型有界性传递。右侧首项中
$$
              w_y c_J-b_J(y)c_W=w_y D_z b_J(y)-b_J(y)D_z w_y
$$
是平方可积的，另一项两份差均有有限跳能，由 Cauchy 传递。对仿射 $q$ 取趋一大截断，左边由 t13t [法向仿射通量](../../20261211-conformal-locality/choice/comparison/flux.md)的远尾极限取值。右边一端在紧片，另一端去无穷时 07 全平面尾给 $|z|^{-6}$ 的 $k,c_J^2,c_W^2$ 均值密度上盖，允许 $q_z^2$，故仍成立。

把 $a=p a_J$ 代入 (2) 并对 $J$ 求和。首项用 $D_z a_F=\Phi''(r_y)D_zr_y$、$D_z a_U=-r_y D_z a_F$，得到 $\Sigma$ 第一项。第二项交换一次位置，先删去对角带，可写成
$$
  2 E\iint p_y q_z k(y,z)
     [w_z u_y\Phi(r_y)-w_y u_z\{\Phi(r_y)+(r_z-r_y)\Phi'(r_y)\}]
                                       \,M(dy)M(dz).
$$
加减 $w_y u_z\Phi(r_z)$，保留非负余量，对反对称项配回 $p_yq_z-p_zq_y$。其绝对可积性由两端差各有一次跳能给出。去掉对角带得 (1)。

## 刚体检验

设 $q(y)=q_0+\ell\cdot y$。在坐标 $(y,t)$ 上对 $U,F$ 作速度 $(t\ell,-q(y))$ 的刚体移动，对已反射到上侧的 $W$ 作相反速度。记新梯度为 $u_s,v_s,w_s$。若三份读数均有分离刚体导数，则
$$
 \left.\frac{d}{ds}\right|_{s=0}
                 \int p\, w_s u_s\Phi(v_s/u_s)d\mu
                              =\mathcal I(p,q).                     \tag{3}
$$
因为刚体响应在上端正是 $L_q u_J$，在下端为 $-L_q u_W$。留出固定正高度余量，刚体微分可在 $\operatorname{Dom}\sqrt A$ 内进行，所有梯度在紧参数段有共同上盖，两个正梯度有正下界。普通链式法则和 $\delta=D^*$ 即得 (3)。$q$ 一般紧支时，(1) 给分部积分配对，并未假定存在一族对应曲面能量测度的强导数。

取 $W=U$，$\Phi(a)=a^2/2$，参考 $H$ 也选为 $U$。此时 $u=w=1$，$r=b_F$，(1) 变为
$$
 \begin{aligned}
  \langle L_p u_F,L_q u_F\rangle
       -\langle\delta(p b_F^2), L_q u_H\rangle
      ={}&E\iint p_yq_z
          \big[|D_z b_F(y)|^2+k(y,z)|b_F(y)-b_F(z)|^2\big] M(dy)M(dz)\\
         &+\tfrac12 E\iint (p_yq_z-p_zq_y) k(y,z)
                                 (b_F(y)^2-b_F(z)^2) M(dy)M(dz).
 \end{aligned}                                                       \tag{4}
$$
特别左边包含真面区域法向通量的平方配对及一个散度扣项。对任意 $p,q\ge0$，与反向式相加后不再有对角接触。此式可检验有关反射对称及零号项的推导。尚未据此令非局部逆质量梯度消失。
