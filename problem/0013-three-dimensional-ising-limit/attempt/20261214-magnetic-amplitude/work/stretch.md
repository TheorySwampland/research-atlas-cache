# 一个正场剪切恒等式与两份非负权

用[空间矩 (1)–(3)](weighted.md)、[实背景 Ward (1)][ward]、[局部实源 (1)–(4)][source]、[正场端表赔率 (12)][mass]以及各自前提。记 $T=T_R=R^3g_R$，$h=s/T$，$s$ 在任意固定正紧段。下文 $h$ 是指数中的均匀磁源。按[模板定标 (1)][unit]令
$$
      P_i=\sigma_0(\sigma_{e_i}+\sigma_{-e_i})/2,\qquad
      J=B_{11}-B_{22}=-(P_1-P_2)/l_D,\qquad l_D>0 .
$$
这是一枚真实格上的最近邻读数，$E_h J=0$。设
$$
 \begin{aligned}
     K_h(x,y)&=\langle J\ ;\sigma_x\ ;\sigma_y\rangle_h,\\
     U(h)&=\tfrac12\sum_x x_1^2 E_h[J\sigma_x],\\
     V(h)&=\tfrac12\sum_{x,y} x_1 y_1 K_h(x,y).
 \end{aligned}
$$
固定 $h>0$ 时，所有这些和及其任意固定阶的导数按站绝对收敛。用包含最远站的空环带作分离并消去独立组的联合累积量即可，见[空间矩稿](weighted.md)关于胞求和的论证。正场参数在固定小邻域内有共同尾界。此处 $V$ 是二次响应，与该稿记对数的 $V(t)$ 分开。

## 压力的空间二阶矩

对某个 $\epsilon>0$，
$$
 \boxed{\begin{aligned}
         -U(h)&\ge0,\qquad V(h)\ge0,\\
         V(h)-U'(h)&= Z(h)\left(1+O(R^{-\epsilon})\right),
         &Z(h)&=\tfrac12\sum_x x_1^2 C_h(x).
 \end{aligned}}                                                       \tag{1}
$$
撇指对真实 $h$ 求导，无归一因子。可直接用未定标的最近邻差读出
$$
 \boxed{\displaystyle
       \frac{1}{4 Z(h)}\sum_{x,y}(x_1-y_1)^2
        \langle P_1-P_2\ ;\sigma_x\ ;\sigma_y\rangle_h
                            =l_D+O(R^{-\epsilon}).}                  \tag{2}
$$
特别地，尽管 $Z$ 和磁单位允许对数修正，这个比值没有任意固定的对数阶漂移。该式的剪切一端可碰到任一磁腿。未把零场分离核的缩放式外推至重合。

## 两张斜镜

记 $u_x=x_1+x_2,\ v_x=x_1-x_2$。由坐标交换和变号，
$$
      U=\tfrac14\sum_x u_xv_x E_h[J\sigma_x],\qquad
      V=\tfrac14\sum_{x,y}u_x v_y K_h(x,y).
$$
先在对称自由盒作轨道求和。按[径向符号 (1)][sign]的两张斜镜，用 $(-1)^{ab}$ 的四色约定，$J=2\sigma_0 Z_{11}(e_1)/l_D$。第一式只留下 $-|u_xv_x| Z_{11}$，故每轨道非正。第二式中两份含单独磁化的扣项各因一个奇权消去。两磁腿分别留下 $|u_x| Z_{10}$ 与 $|v_y| Z_{01}$。与 $J$ 配对是非负单项式，均匀背景只在各轨道添加非负的 $00$ 场。两标属同一轨道或在镜上也可逐轨道求和，先固定有限个完整轨道，再送体积至无穷，最后按绝对收敛送轨道截断至无穷。此步没有给单个 $K_h(x,y)$ 定号。

由导数公式和两磁腿的对称性，
$$
            U'-V=\tfrac14\sum_{x,y}(x_1-y_1)^2 K_h(x,y).             \tag{3}
$$
所以只须估计 (3)。

## 无散仿射检验

记 $M=\operatorname{diag}(1,-1,0)$，取紧支光滑无散速度 $v$，在半径四的球内等于 $M a$。可将向量势 $(0,0,a_1a_2)$ 光滑截断后取旋度。取质量一、支在单位球的光滑 $w$，及在半径二以内为一、支在半径三内的光滑 $\chi$。令 $L=R^\delta$，$\delta>0$ 充分小，$D=LR$。写 $a=x/D,\ d=y/D$。用二变量窗
$$
           W(a,d)=(a_1-d_1)^2 w(a)\chi(d).
$$
这是一份固定有限和 $\sum f(a)g(d)$。对[实背景 Ward (1)][ward]的源 $s+\alpha f+\beta g$ 在 $\alpha=\beta=0$ 取混合导数，求和后有
$$
 \begin{split}
 &T^{-2}\sum_{z,x,y} Dv(z/D):
                 \langle B(z)\ ;\sigma_x\ ;\sigma_y\rangle_h W(a,d)\\
 &\qquad=-T^{-2}\sum_{x,y} C_h(x-y)
          \big(v(a)\cdot\nabla_a+v(d)\cdot\nabla_d\big)W(a,d)
                                      +O(R^{-\epsilon_1} L^C).      \tag{4}
 \end{split}
$$
确实 $Dv$ 无迹，所有标量项直接消去，$\operatorname{div}((s+\alpha f+\beta g)v)$ 在原点参数值等于零。其余两项各给一次协方差。

核算误差。对参数在小实段内，未微分余量为 $O(L^4 R^{-\epsilon_0})$。等式两端前三阶导数均为 $O(L^C)$，无需假设余量有此前三阶的负幂。以 $z$ 为心给定半径 $2R$ 盒外记录，在盒内使用[局部实源][source]的复分子估计，$R^3 B$ 与任意固定个盒内磁窗导数的未归一配对有共同上盖。这里取无迹分量即可，壳的 $I$ 项消失。分母在实轴有共同下界。盒外磁窗每个除以 $T$，切成 $O(L^3)$ 个 $R$ 盒，每个固定次绝对矩由同稿的实场指数估计控制。用条件期望先积内盒，再对外端 Hölder，得到每锚点 $C R^{-3}L^C$。另一端只有磁窗，分盒直接给多项式界。故取步长 $R^{-\epsilon_0/3}$ 作两次差商即得 (4)，再取 $\delta$ 小以保留严格负幂。

在左边将 $Dv$ 换为 $M$，两边将 $\chi$ 换为一。删去的每一项都有至少一对点相隔 $\gtrsim D$，若 $|z|$ 或 $|y|$ 更大，则用实际最大距离。逐站用[正场环带][mass]给多项式乘 $e^{-cL}$ 的总误差。这里即使付 $R$ 的固定大幂也无碍。补齐后，左边将 $z$ 平移至零，右边保留 $x-y$，得
$$
    \frac D{T^2}\sum_{x,y}(x_1-y_1)^2 K_h(x,y)
         =-\frac {2D}{T^2}\sum_x x_1^2 C_h(x)
                                      +O(R^{-\epsilon_2}).           \tag{5}
$$
具体地，$\sum_x w(x/D)=D^3+O_N(D^{-N})$；速度同时作用两点差方给二倍原差方，作用在 $w$ 时积分为零，因 $\operatorname{tr}M=0$，格和同样有任意负幂误差。被乘的级数有固定多项式上盖，由裸站有界性及空环带即可。$Z(h)\asymp T^2/R$ 由[空间矩 (2)](weighted.md)给出。将 (5) 代回 (3)，得到 (1)–(2)。

[ward]: ../../20261212-ising-trace-ward/background.md
[source]: ../../20261212-ising-trace-ward/source.md
[sign]: ../../20261212-ising-trace-ward/radial.md
[unit]: ../../20261212-ising-trace-ward/unit.md
[mass]: ../../20261211-tangent-uniqueness/entropy/mass.md
