# 一份固定的半空间应力，同时读磁接触和反射二点

Lacia，`ising-trace`。固定题定最近邻、单位耦合、精确临界、零场无限自由态。沿用[全阶无迹插入 (1)–(4)](mixed.md)、[迹导数 (1)–(6)](force.md)和[单站接触 (1)–(2)][site]。连续运动用 `t16w` 的[分离代表 (1)–(4)][sep]及[接触公式 (1)–(5)][contact]。本端首次取原稿 `9e928d81`，幂速和双镜版本按[固定定标](unit.md)。**条件性手证，未形式化。**

## 先给真正有限支撑的梯度

记 $\delta_i=(\tau_{e_i}-\tau_{-e_i})/2$，$B$ 取[固定定标 (1)](unit.md)。令
$$
 \begin{aligned}
      m_z&=\tanh\!\left(\beta_c\sum_{x\sim z}\sigma_x\right),\\
      L_j(z)&=\frac{\sigma_z-m_z}{1-m_z^2}\,\delta_j\sigma_z,\\
      U_j(z)&=-3\sum_i\delta_i B_{ij}(z)-3 L_j(z).
 \end{aligned}                                                       \tag{1}
$$
$L$ 的符号和单位是[单站稿][site]中 $d_z$ 改为 $-\tfrac12 d_z$。$U$ 是固定支撑、中心化、翻号偶的立方极向量。对任意实际磁列 $X_R\Rightarrow X$，固定实光滑紧支窗 $f_i$，$G_R=\prod_i X_R(f_i)$，$X_R$ 如[混合稿](mixed.md)。取任意实光滑紧支速度 $v$，有
$$
       \lim_R R\sum_z E[U(z)\cdot v(z/R)G_R]
                     =-\mathcal T_0((\operatorname{div}v)I;\mathbf f).
                                                                       \tag{2}
$$
**磁窗可重叠且可穿过插入。** 具体地，$L_j$ 在给定其余自旋后均值为零，与 $\sigma_z$ 配对后给 $\delta_j\sigma_z$。用 [单站稿 (2)][site] 作一次分部，$R\sum L_j v_j$ 给 $\sum_i C_n[i\gets-\operatorname{div}(f_i v)]$，同站两腿以上误差至多 $C R^4(R^3g_R)^{-2}=O(R^{-2+2\gamma})$，这里 $g_R^2=q_{\lfloor R\rfloor}$，$1/2<\gamma<3/4$。第一项 $-3\operatorname{div}_{\rm c} B$ 给 $3\mathcal T_0(e^0(v);\mathbf f)$，由格点分部和[混合 (1)](mixed.md)；$R\delta_i v_j$ 的测试误差在固定阶光滑范数为 $O(R^{-2})$。相减用[接触 (3)][contact]即得 (2)。上述配对在速度支撑固定时受某固定阶光滑范数一致控制，所以速度也允许依 $R$ 在该范数收敛。

若无接触，$L$ 与任何不读该站的函数配对精确为零。故[迹导数 (6)](force.md)的两端都可以用 $U$。特别，
$$
 \begin{aligned}
     |E[U_i(0)U_j(x)]|&\le C(1+|x|)^{-8},\\
     E[U_i(0)U_j(x)]&=-\delta_i\delta_j C_R(x)+O(|x|^{-8-\tau})
         \qquad (R\lesssim |x|\lesssim R^{1+\epsilon_0}).
 \end{aligned}                                                       \tag{3}
$$
$C_R$ 是幂宽单元在原格的自配对，第二行用[迹导数稿末节](force.md)。这里尤其没有对 $U$ 的同站方差作删去接触的操作。

## 一个单位源

固定整 $d\ge8$、$o=d e_3$。取非负光滑函数 $\omega$ 于单位球面，积分一，支在 $n_3>3/4$。可关于第三轴旋转不变。置
$$
          k(z)=|z|^{-2}\,\frac z{|z|}\,\omega(z/|z|).
$$
这是局部可积向量，$\operatorname{div} k=\delta_0$。对紧支测试沿每一射线分部，只有球心的通量，侧壁没有任何项。

以 $o+2\mathbb Z^3$ 为中心铺边长二的闭立方。若 $z=u+e_i$、$u\in o+2\mathbb Z^3$，令 $k_i^{\rm lat}(z)$ 为从 $u$ 的立方经正 $i$ 面出去的 $k(\cdot-o)$ 通量的**两倍**，其余格站置零。记为 $K_i(z)$。则
$$
        \sum_i\delta_i K_i=\mathbf1_o,\qquad
        |K(z)|\le C(1+|z-o|)^{-2},\qquad
        \sum_{|z|\le N}|K(z)|\le C N\quad (N\ge d).
                                                                       \tag{4}
$$
其他宇称处每个差分都为零。在中心格上，中心差分的二分之一恰抵消通量系数二。非零 $K$ 满足 $z_3\ge d-2+c|z-o|$。这套格流是确定的，不需为每一对测量选一条单独路径。

定义一份固定的原格插入，$x$ 是锚点，
$$
      \boxed{\quad
      \Theta^+(x)=-\sum_{z\in\mathbb Z^3} K(z)\cdot U(x+z),\qquad
      T^+_{ij}(x)= B_{ij}(x)+\tfrac13\delta_{ij}\Theta^+(x) .
      \quad}                                                         \tag{5}
$$
取 $K^-$ 为 $K$ 对水平面的向量反射，定义 $\Theta^-,T^-$。$\Theta^-(0)$ 正是 $\Theta^+(0)$ 的原格反射。因 (3) 第一行可和，有限系数 $c$ 有 $\|\sum c(z)\cdot U(z)\|_2^2\le C\sum|c(z)|^2$。于是 (5) 在**原 Gibbs 概率的整个 $L^2$** 中无条件收敛，截到半径 $N$ 的误差 $O(N^{-1/2})$。它不必有界或绝对收敛。两份选择分别读各自半空间，$\Theta^\pm$ 远离零面，$B$ 只在锚点一圈。

## 读一个应力与任意重叠磁窗

对任意紧支光滑对称矩阵 $H$，同一 $\Theta^\pm,T^\pm$ 有
$$
      \boxed{\quad
      \lim_R E\left[\sum_x T^\pm(x):H(x/R)\,G_R\right]
                         =\mathcal T_0(H;\mathbf f) .
      \quad}                                                         \tag{6}
$$
特别 $H=e(v)$ 时，极限为 $\sum_i C_n[i\gets-\operatorname{div}(v f_i)]$。本式包含所选单位的磁接触。

取 $H=\rho I$。在 (5) 中把权移到 $U$ 上，令
$$
           v_R(y)=R^{-1}\sum_z K(z)\rho(y-z/R).
$$
标量求和正是 $-R\sum_x U(x)\cdot v_R(x/R)$。对固定 $R$，先在有限个锚点上加和，$L^2$ 收敛允许改序。$v_R$ 在任意固定紧集以任意阶导数趋于 $v=k*\rho$。这是 (4) 的面片求和，远离尖点时 $K_i$ 相应的非零宇称站密度 $1/8$ 与面面积四、通量倍数二配平；尖点附近半径 $\epsilon$ 的贡献由 (4) 至多 $C(\epsilon+1/R)$。微分只作用于 $\rho$。特别 $\operatorname{div}v=\rho$。

在 (2) 使用乘平滑截断的 $v_R$，截到物理半径 $L$，让 $R\to\infty$。说明两侧舍去的尾部。令 $L$ 大过所有支撑直径与中心位置的固定倍。当 $|x|>LR$ 时，$|v_R(x/R)|\lesssim(R/|x|)^2$，$L_j(x)$ 与 $G_R$ 配对为零。把 $\delta_i B_{ij}(x)$ 的格差移给全部磁窗的共同反向平移，其二次范数至多 $C/R$。$B(x)$ 先作半径 $|x|/4$ 的外预测，二次范数至多 $C |x|^{-3}$。于是原格求和尾贡献至多
$$
             C\sum_{|x|>LR}(R/|x|)^2 |x|^{-3}\lesssim L^{-2}.
$$
极限中 $\operatorname{div}(\chi(\cdot/L)v)-\rho$ 只在远环带，大小 $O(L^{-3})$，配磁窗可用[分离壳上盖][sep]再乘 $O(L^{-3})$。总误差趋零。故 (2) 加一次负号给 $\mathcal T_0(\rho I;\mathbf f)$。另一方向相同。无迹部分由[混合 (1)](mixed.md)得出。所有估计在固定支撑由有限阶测试范数控制，因此也可用核定理读作混合分布的收敛。

## 读两个反射分离的迹

设 $x=(y,n),n\ge0$，$R=|x|$ 充分大。则
$$
 \boxed{\begin{aligned}
        C_{\rm ref}(x)&=E[\Theta^-(0)\Theta^+(x)]
                                  = C_R(x)+O(R^{-6-\epsilon}),\\
         |C_{\rm ref}(x)|&\le C(1+|x|)^{-6},\qquad
                         C_{\rm ref}(ne_3)\ge0 .
 \end{aligned}}                                                      \tag{7}
$$
特别沿任意实际磁列 $X_R\Rightarrow X$，$R^6 C_{\rm ref}(x_R)\to b_X(t)$ 若 $x_R$ 在闭正半空间且 $|x_R|/R\to t>0$。法向使用的是一份读数的 OS 反射平方。条件到锚点所在的整面，$\psi=E[\Theta^+(0)\mid\sigma_\Pi]=E[\Theta^-(0)\mid\sigma_\Pi]$，则对所有 $n\ge0$，
$$
                 C_{\rm ref}(y,n)=E[\psi\,\tau_{(y,n)}\psi].         \tag{8}
$$
这是面 Markov 性。**没有声称**两份同向的未投影锥函数也满足 (7)，也未将条件后的 $\psi$ 用于跨面磁接触。

证明 (7)。写左端第一份的位移为 $z$，第二份为 $w$。支撑锥分开给
$$
            |x+w-z|\ \gtrsim\ R+|z|+|w| .
$$
当竖向距离不小于横向的固定倍时直接用第三坐标；否则 $|z|+|w|$ 要么可与 $R$ 比拟或更大，这时仍用第三坐标，要么两项偏移都小，用原距离。故 (3) 第一式及 (4) 的一次绝对值界在每档 $R+|z|+|w|\asymp s$ 付 $C s^{-8}s^2$。这证明绝对收敛与六次上盖。

将各个格流乘以在半径 $N=\lfloor R^{1+\epsilon_0/2}\rfloor$ 内为一、$2N$ 外为零的光滑截断。实配对尾部 $O(N^{-6})$。在截断内按 (3) 第二式把 $U_i(z),U_j(x+w)$ 的配对替为 $\delta_{z,i}\delta_{w,j} C_R(x+w-z)$，误差总和 $O(R^{-6-\tau})$。两次分部，不再有负号。按 (4)，各截断格流的散度为相应点质量加上半径 $N$ 环带内的有号误差，其总变差 $O(1)$，因为截断梯度 $O(1/N)$。只要出现一项这种误差，配对中的距离就可比于 $N$，仍在[迹导数稿末节](force.md)的范围内，$C_R=O(N^{-6})$。剩余为 $C_R(x+2d e_3)$，由一阶差分可用 $O(R^{-7})$ 代价换回 $C_R(x)$。证毕。

同样在分离两端，一端换成 $B$ 的任意分量时只需作一次分部，使用[迹导数 (5)](force.md)和 $E[U_i(0)B(x)]=O(|x|^{-7})$。两端皆为 $B$ 时直接用[固定定标 (1)](unit.md)。故对 $T^-(0)$ 与 $T^+(x)$ 的全部张量分量，在 $R^6$ 单位下也有相应连续应力的分离二点。这里对负侧选择反射的锥，张量指标若再反射要按通常的张量规则加号或变号。

## 使用界限

(5) 是原格上的半空间实现，具有两个不同的检验。单端配所有磁窗按 (6)；两端配对按 (7)，可再用 (8) 变成同一固定面函数的普通相关。实际连续混合分布是已经有壳局域性的指定应力。没有断言 (5) 是有限支撑或在每个格距都有精确局部守恒，也没有把两份锥穿过彼此后的配对定义为分离应力。若只关心 (7)，$L$ 在原格即消失，故仍只要磁四点。对 (6) 这个接触项不能扔掉。

[site]: ../20261202-comparator-b-d/work/exact-spin-ward-contact.md
[sep]: ../20261211-conformal-locality/stress/separated.md
[contact]: ../20261211-conformal-locality/stress/contact.md
