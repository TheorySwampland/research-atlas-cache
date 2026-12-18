# 普通响应与奇镜响应的同路比较

[一个剂量的判据](direct-mirror.md)中，$b_R$ 表示普通倾斜磁化除以零场方差，$a_R$ 表示奇镜梯度二点的相对保留率。以下把它们都写成同一种带连续参数的最近邻游走。路径可重复站或键。对同一条未接触镜面的路径，奇镜读数逐点不超过普通读数。因此在 (9) 中，剩下需比较的是两种零场路径抽样。此项未解决。游走的终端均匀性、首次访问及细线代价见[终点稿](direct-hit.md)。

## 一张有限镜像图

仍用以原点为中心的自由盒，先固定一个轴 $i$。记开放半盒为 $H$，镜面站为 $P$，对折坐标 $s_x=(\sigma_x+\sigma_{\theta x})/2$，$d_x=(\sigma_x-\sigma_{\theta x})/2$，$x\in H$。在 $x\in P$ 上令 $s_x=\sigma_x$。$s$ 图为 $H\cup P$，$d$ 图为 $H$。自旋基准测度在每个半盒站均匀选择 $(1,0),(-1,0),(0,1),(0,-1)$，在平面为独立公平符号。两份图的内部键均为 $2J_{xy}$，连接平面的键只有 $s$ 图上的 $2J_{xy}$，面内为原来的 $J_{xy}$。写作 $J^s,J^d$。

记原来镜偶的正场为 $h$，半盒 $p_x=2h_x$，面上 $p_x=h_x$，故 $Y=\sum p_x s_x$。因镜偶，$A_i,B_i$ 为纯 $d$ 线性型，半盒上的两组系数分别写作 $l,k$。在[高斯混合](direct-mirror.md)设定下，$h>0$ 且 $l,k\ge0$。

给定各站的衰减量 $0\le \lambda_x\le 1$，把同时适用的两色键都改成 $\lambda_x\lambda_y J^c_{xy}$，场改成 $\lambda_x p_x$。指定站集 $A$ 全部取颜色 $c$，即 $s$ 或 $d$ 对应的非零坐标。若 $A$ 碰平面则只准选 $s$，且平面站本来就是 $s$。记保留此事件的未归一配分为 $Z^c_{\lambda,A}(p)$。不改键、不限颜色的原配分为 $Z(p)$。定义剩余压力比

$$
  L_c(\lambda,A;p)=
       \frac{Z^c_{\lambda,A}(p)/Z^c_{\lambda,A}(0)}{Z(p)/Z(0)} .
$$

## 正权展开

一条 $c$ 色游走为 $\gamma=(x_0,\ldots,x_m)$，另带参数 $t_0,\ldots,t_m\in[0,1]$。初始 $\lambda^{(0)}\equiv1$，第 $r$ 步将 $\lambda^{(r)}_{x_r}$ 乘 $t_r$，其余不改，得 $\lambda^{(r+1)}$。写 $\lambda=\lambda^{(m+1)}$，$A=\{x_0,\ldots,x_m\}$。给游走以零场权

$$
  dw_c(\gamma,t)
   =\left(\prod_{r<m}\lambda^{(r)}_{x_r}\lambda^{(r)}_{x_{r+1}}
                                  J^c_{x_r x_{r+1}}\right)
      \lambda^{(m)}_{x_m}\frac{Z^c_{\lambda,A}(0)}{Z(0)}
                     \,dt_0\cdots dt_m .                            \tag{1}
$$

取积分时含长度与站列求和。有限图上有

$$
 \begin{aligned}
  E_Y s_x&=\int_{x_0=x} p_{x_m} L_s(\lambda,A;p)\,dw_s ,\\
  E_Y d_xd_y&=\int_{x_0=x,\,x_m=y} L_d(\lambda,A;p)\,dw_d ,\\
  E_0 c_xc_y&=\int_{x_0=x,\,x_m=y} dw_c .
 \end{aligned}                                                       \tag{2}
$$

第三行的 $c_x$ 代表相应颜色的自旋坐标。

**证明。** 给任意一种颜色 $c$ 另记未缩放的外场 $v$，另一色的场在此证明中保持给定值，所有场仍按当前 $\lambda$ 乘上站因子。带 $c_x$ 插入且已有站集 $B$ 被指定为 $c$ 的未归一和记作 $N_x(\lambda,B)$。将站 $x$ 的全部衰减再乘 $t$，记为 $\lambda'$。$t=0$ 时插入的期望为零。对 $t$ 作一次积分，利用 $c_x^2$ 就是站 $x$ 的颜色指示，得

$$
 N_x(\lambda,B)=
 \int_0^1\left[
    \lambda_x v_x Z^c_{\lambda',B\cup\{x\}}
    +\sum_y\lambda_x\lambda_y J^c_{xy} N_y(\lambda',B\cup\{x\})
         \right]dt.                                                \tag{3}
$$

另一色的所有导数项均带同站的两色乘积，恒为零。在平面用 $s_x^2=1$。对 $s$ 取 $v=p$ 得 (2) 第一行。对 $d$ 沿 $v_y$ 在 $v=0$ 求导，终点的 $v_{x_m}$ 以外的导数都乘一个零，得到第二行。对零场的任一色同样求导得第三行。

为证可迭代到底，固定有限图。长度 $m$ 的未终止项中，若站 $x$ 在前 $m$ 步出发了 $k_x$ 次，仅出发端的衰减相乘再积分就给 $1/k_x!$，到达端衰减至多一。故每条路径的衰减积分至多 $|V|^m/m!$。路径条数和键权连乘至多指数增长，余下配分及任意固定阶场导数在紧场段有统一上盖。所以上述展开绝对收敛，且允许逐项求导。

## 同一路径的有方向比较

对 $A\subset H$，任意 $\lambda$ 有

$$
      \frac{Z^d_{\lambda,A}(p)}{Z^s_{\lambda,A}(p)}
       \ \le\ \frac{Z^d_{\lambda,A}(0)}{Z^s_{\lambda,A}(0)}
       \ \le\ 1 .                                                  \tag{4}
$$

若 $A$ 外 $\lambda=1$，还有

$$
 \boxed{\qquad
   L_d(\lambda,A;p)
    \ \le\ \exp[-D(A\cup\theta A,h)]\ \le\ L_s(\lambda,A;p) .
          \qquad}                                                  \tag{5}
$$

这里 $D$ 用[完全删站](direct-mirror.md)的记号。

先验证条件选择器的序。写 $S\subset H$ 为取 $s$ 色的站。其未归一权为

$$
                Z_s(S\cup P;\lambda,p)\,Z_d(H\setminus S;\lambda,0)
$$

乘与 $S$ 无关的常数。两因子在各自的站集上均对数超模。确实 $\log Z$ 对非负场及键的参数坐标非减且混合二阶导数非负，由 Griffiths 不等式。诱导子图在两个站集的交上取逐参数最小值，在并上至少取逐参数最大值。取补集保持对数超模。故 $S$ 满足 FKG 格条件，固定若干颜色后仍然如此。条件于 $S$，两色是两张独立的铁磁 Ising 图。

于是 $s$ 色的正场磁化和 $s$ 键二点随 $S$ 非减，$d$ 键二点随 $S$ 非增。加大任一 $s$ 场时，选择器也向 $s$ 方向增大，因为条件配分的对数导数随 $S$ 非减。特别地，强制 $A$ 为 $s$ 时的单站 $s$ 磁化至少是强制 $A$ 为 $d$ 时的值。沿着 $p$ 积分得 (4) 第一半。零场下先关掉所有连接镜面的键，此时两色可全换，有等号。再加回这些键，条件 $s$ 键二点的同一序给出第二半。

对 (5)，在指定 $A$ 为 $s$ 的条件下，将 $\lambda|_A$ 自零恢复到指定量，只影响 $s$ 键与正场。对数配分增量 $\log Z^s(p)-\log Z^s(0)$ 不减，由上一段条件选择器的序和条件图内的 Griffiths 不等式。指定 $A$ 为 $d$ 时只恢复 $d$ 键，此增量不增。起点两种情况下 $A$ 与外部脱开，剩余的场配分比均为完全删去 $A\cup\theta A$ 时的值。得 (5)。

## 只在普通路径测度中看差

由 (2)，$d\pi_i=p_{x_0}p_{x_m}\,dw_s$ 是概率，因 $E_0Y^2=1$。下标 $i$ 表示用哪个轴的镜像图。从三个轴均匀选择，得到 $\pi$。定义

$$
  r_\gamma(p)=\frac{Z^d_{\lambda,A}(p)}{Z^s_{\lambda,A}(p)},\qquad
  F_\gamma=3\frac{l_{x_0}k_{x_m}}{p_{x_0}p_{x_m}}.
$$

触面游走把两个量都设为零。正侧两色键的系数相同，故未触面游走上 $dw_d=r_\gamma(0)\,dw_s$。写 $L_s=L_s(\lambda,A;p)$，有

$$
 \begin{aligned}
   \alpha_R &=E_\pi [F_\gamma r_\gamma(0)],\\
   b_R &= E_\pi L_s,\qquad
   \alpha_R a_R=E_\pi[L_s F_\gamma r_\gamma(p)].
 \end{aligned}                                                       \tag{6}
$$

所有这些等式均在同一有限盒成立，且没有另一剂量。若 $f=p_{(1,1,1)}$ 是标准高斯，则 $F_\gamma=3(x_0)_i(x_m)_i/R^2$ 于未触面路径上。一般混合只多出起点处各高斯分量逆方差的加权平均。

在 $F_\gamma r_\gamma(0)>0$ 上，$L_s r_\gamma(p)=L_d r_\gamma(0)$，其余路径约定涉及 $L_d$ 的乘积为零。于是

$$
 \boxed{\quad
   \alpha_R(b_R-a_R)=E_\pi[F_\gamma r_\gamma(0)(L_s-L_d)]
        -\operatorname{Cov}_\pi(F_\gamma r_\gamma(0),L_s) .
           \quad}                                                  \tag{7}
$$

首项由 (5) 非负。对固定 $R$ 令自由盒耗尽后，左边收敛。若右侧两项不分开取极限，仍可用协方差的上极限控制左边。对任意 $\lambda,A$ 条件选择器给 $L_s\ge0$，而 $E_\pi L_s=b_R\le1$。要避免额外的高阶条件矩，可直接使用下段的完全删除版本。

## 在整图删站后只剩一个协方差

令 $C_\gamma=(A\cap H)\cup\theta(A\cap H)\cup(A\cap P)$，$U_\gamma=e^{-D(C_\gamma,h)}$。对触面的 $s$ 路径，(5) 右半同样成立，平面各站关耦合时一起将场归零即可。由 (5) 与 (6)，

$$
 \boxed{\quad
    \alpha_R(b_R-a_R)
        \ge -\operatorname{Cov}_\pi\big(F_\gamma r_\gamma(0),\,U_\gamma\big).
             \quad}                                                \tag{8}
$$

右边两个变量一个为非负且均值 $\alpha_R$，另一个在 $[e^{-1/2},1]$。没有依赖体积的上盖损失。因而[单剂量判据 (4)](direct-mirror.md)在下列条件下成立。对每个允许的 $f$，若

$$
 \limsup_{R\to\infty}\ 
 \sup_{T\ge R}\int_R^T
    \left[\limsup_{V\uparrow\mathbb Z^3}
       \operatorname{Cov}_\pi\big(F_\gamma r_\gamma(0),U_\gamma\big)\right]
       \frac{ds}{s}\ \le\ 0 ,                                       \tag{9}
$$

其中被积式的原格半径为 $s$，则 $\mathrm C$。也可保留 (7) 首项去抵扣协方差。已经证明的条件选择器正关联作用在给定路径时，(9) 所问的是改变路径及两个端点后的加权相关，尚未由前者推出。
