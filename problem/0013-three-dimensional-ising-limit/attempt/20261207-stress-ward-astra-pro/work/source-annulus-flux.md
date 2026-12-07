# 把磁端周围的环和收回两层边界

沿用[原两磁窗及立方环](magnetic-source-annulus.md)。令 $q=e_1$，$y$ 为上磁端，$z$ 为下磁端。整数 $1\le k<L=o(R)$，记
$$
 S_{k,L}(y)=\{X:k<\|X-y\|_\infty\le L\}.
$$
环不含 $y$。充分大的 $R$ 时它与下磁窗有正宏观间隔，且整环及其一格邻域都在物理上半空间、在紧支位移为一的区域。以下使用的内外两层面属于这个随磁端移动的环。

$J_X=(b_{X-q,X}-b_{X,X+q})\mathbf1_{\ell_X=3}$ 为原高温图的四奇键取向。令 $\mathcal J_{k,L}$ 表示该环内 $J_X$ 的有源期望乘 $R\mu_R(y,z)$ 的全和，其中 $\mu_R=A_R^{-2}g(y/R)f(z/R)G(y,z)$。另令 $\mathcal V_{k,L}$ 表示同一区域原 Wick 四次漂移 $V_X^{(4)}$ 与 $\sigma_y\sigma_z$ 按 $R A_R^{-2}g(y/R)f(z/R)$ 的全和。两种观测的真空均值均为零。则一致有
$$
 |\mathcal J_{k,L}|+|\mathcal V_{k,L}|\le C\chi_L.                  \tag{1}
$$
两者还可分别写成远磁窗一阶导数与明确的原格相关核的配对，绝对误差 $O(\chi_L/R^2)$。这用到环内不含任一磁端。

## 在每对磁端处先作散度求和

写 $d_X=\sigma_{X-q}-\sigma_{X+q}$，$W_X=\sum_{i=2,3}(\sigma_{X+e_i}+\sigma_{X-e_i})$。对 $X\in S_{k,L}(y)$，两种读数都归结为
$$
 \left\langle d_X(c_0\sigma_X+c_1W_X)\sigma_y\sigma_z\right\rangle . \tag{2}
$$
对于 $G(y,z)\mathbb E^{yz}J_X$，取
$$
             (c_0,c_1)=\frac{1}{2d_0^2}\big(-(4t+d_0),1\big),
 \qquad t=\tanh\beta_c,\quad d_0=t^{-1}-t .
$$
非磁端上，$m_X\ne0$ 时 $\ell_X=1$ 或 $3$，因而 $J_X=m_X(\ell_X-1)/2$。将 $d_0 b_e$ 逐槽换成键自旋减 $t$ 得 (2)，轴键与被乘的横键始终不同。[奇键换源](quartic-odd-edge.md)

对于 $\langle V_X^{(4)}\sigma_y\sigma_z\rangle$，令
$$
 a_1=\frac{\tanh(4\beta_c)+2\tanh(2\beta_c)}8,\qquad
 a_3=\frac{\tanh(4\beta_c)-2\tanh(2\beta_c)}8<0 .
$$
取四个横邻自旋的三元乘积之和 $e_3$，则 $\tanh(\beta_c W_X)=a_1W_X+a_3e_3$。当 $d_X\ne0$ 时，这也是给定中心以外所有自旋后 $\sigma_X$ 的条件均值。由 $V_X^{(4)}=d_X(e_3-g_3 W_X)$，式 (2) 成立，取
$$
                  (c_0,c_1)=(1/a_3,-a_1/a_3-g_3).
$$
这里使用的条件期望可保留 $\sigma_y\sigma_z$，因为 $X\ne y,z$。这个等式适用于整个 Wick 四次读数，包含原六点全连通项和 $(3+1)(1+1)$ 分裂项。[七点上的单点条件分解](fixed-root-cancellation.md)

将 $d_X(c_0\sigma_X+c_1W_X)$ 写成 $\sum_i [T_i(X)-T_i(X-e_i)]$。一种严格在格上成立的选择为
$$
 \begin{split}
 T_q(X)&=-c_0\sigma_X\sigma_{X+q}
          -c_1\sum_{i=2,3}\big(\sigma_X\sigma_{X+q-e_i}
                              +\sigma_{X+q}\sigma_{X-e_i}\big),\\
 T_i(X)&=c_1d_X\sigma_{X+e_i},\qquad i=2,3 .
 \end{split}
$$
横跨半径 $r=k,L$ 的六个立方界面的面元各有 $O((1+r)^2)$ 个。对 $X$ 求和后得到一个偶自旋量 $T(y)$，每个面元只给固定数目的两自旋乘积，系数含真实的面取向。半径 $r$ 的这批键自旋或对角自旋距 $y$ 均为 $r+O(1)$。两层边界全部保留。对平面耗尽之外的多项式，这里只用有限和。[原通量的各方向分量](shear-projection.md)

## 镜面磁端提供第二条二点线

令 $\theta$ 为过 $y$、垂直 $q$ 的反射。完整的 $T(y)$ 在 $\theta$ 下为奇，因为环对称，而散度 (2) 中的局部观测为奇。因此可对边界清单中的每份 $c_{uv}\sigma_u\sigma_v$ 以
$$
 c_{uv}(\sigma_u\sigma_v-\sigma_{\theta u}\sigma_{\theta v})/2
                   =c_{uv}(D_u S_v+S_uD_v)
$$
替代，其中 $D=(\sigma-\theta\sigma)/2$、$S=(\sigma+\theta\sigma)/2$。对单个面元无需预设镜像在清单里的取向。整体的替代逐配置成立。

记 $u^+$ 为 $u,\theta u$ 中正侧的代表，$v^+$ 同理。若位于镜面，两者均指自身。给定异号点集，$\sigma_y$ 属于同号模型，远磁端必须取差分量才能接到 $D_u$。同号、异号两侧的条件二点均非负。前者随异号域增大而减，后者随之增，原折叠域的 FKG 将乘积上盖为两边缘期望的乘积。若 $z_q<y_q$，得到
$$
 \big|\langle \sigma_y D_uS_v\sigma_z\rangle\big|
 \le \tfrac12\big[G(\theta u^+,z)-G(u^+,z)\big]G(y,v^+) .           \tag{3}
$$
在镜面 $D_u=0$，(3) 给零。另一项交换 $u,v$。第二条二点线连到的正是环心磁自旋，其存在使远于环心的面元多得一次衰减。[固定面折叠与正关联](reflected-split.md)

## 远端梯度与误差

将环心移到原点，按 (2) 的一组系数作出上述 $T(0)$。令 $H_{k,L}(n,p)=\langle\sigma_0T(0)\sigma_{nq+p}\rangle$，$p_q=0$，并取
$$
 B_{k,L}(n,p)=\sum_{m\le n} H_{k,L}(m,p).
$$
这是边界算符的原函数。它在远端位于原环内时也按这个边界算符定义。只在实际涂抹的远磁窗上用 (2) 把它与原读数相连。

对每份 $D_u S_v$，写 $u^+=h q+u_\perp$。在 $n<0$，将 (3) 沿 $m\le n$ 累加，二点镜差恰好收为 $\sum_{b=n-h+1}^{n+h}G(bq+p-u_\perp)$，再乘 $G(0,v^+)/2$。这是 $2h$ 项，$h\le r+O(1)$。对 $n\ge0$ 用 $B_{k,L}(n,p)=B_{k,L}(-n-1,p)$。各线的绝对收敛由同一望远镜界及远处 $G\to0$ 保证。对某一半径 $r$ 的面元，MMS 及立方体内的二点质量给
$$
                       G(0,v^+)\le C\,\frac{\chi_r}{(1+r)^3}.
$$
具体地，$v^+$ 的最大坐标距离至少为 $r-O(1)$，故可先上盖为该尺度的轴向二点，再用较小立方体中 $c r^3$ 个格点的二点质量支付。有限个小 $r$ 可吸收到常数。

对上、下两个固定磁窗的绝对值（或带一次格差的固定光滑包络）求和，每一条尚余的普通二点线在 $A_R^{-2}$ 归一化下的质量都是 $O(1)$，因为其位移仅改变 $O(L)=o(R)$。一层有 $O((1+r)^2)$ 个面元，每份至多 $O(1+r)$ 条二点线。故整个 $B_{k,L}$ 在该磁权下的绝对质量至多是 $C(\chi_k+\chi_L)\le 2C\chi_L$。分部求和及二阶中心截断误差给
$$
 \mathcal J_{k,L}\ \text{或}\ \mathcal V_{k,L}
   =-\frac1{A_R^2}\sum_{y,z}g(y/R)\,
       (\partial_q f)((z+q/2)/R)\,B_{k,L}(z-y)
       +O(\chi_L/R^2).                                               \tag{4}
$$
两种情形分别代入各自的 $(c_0,c_1)$。式 (1) 随即得到。通常红外界给 $\chi_L\le CL^2$。在[两半环的大且反号读数](magnetic-source-annulus.md)中，小量精度上的未知值已只需测 (4) 的边界核与远磁窗梯度的配对。该核的现有绝对上界仍会随 $L$ 增长。

对于四奇键取向，用上述 $(c_0,c_1)$ 的核定义
$$
 \mathcal B_{k,L}=\frac1{A_R^2}\sum_{y,z}g(y/R)
      (\partial_q f)((z+q/2)/R)\,B_{k,L}(z-y),\qquad
 \mathcal W_{\rm rest}^+=\mathcal W_R^+-\mathcal J_{k,L}.
$$
$\mathcal W_{\rm rest}^+$ 包含半空间中除这个环以外的全部锚点。代回[四次、六次的原系数恒等式 (1)](four-odd-bond-balance.md)，得到
$$
 \mathcal D_R^{\rm flat}=(1-r+r\bar\ell_R)\mathcal C_R+
        r d_0\big(\mathcal W_{\rm rest}^+-\mathcal B_{k,L}\big)
               +O(\chi_L/R^2).                                       \tag{5}
$$
对固定紧支位移，把 $\mathcal W_{\rm rest}^+$ 换为其按 $w$ 加权的读数，并加回 $\mathcal L_R^{(q)}(w)$。因此，对 $L=o(R)$，平面 Ward 匹配所需的数值已经具体为
$r d_0(\mathcal W_{\rm rest}^+-\mathcal B_{k,L})=-(1-r+r\bar\ell_R)\mathcal C_R+o(1)$。环的两个线性发散项在这个式子中已经共同计入 $\mathcal B_{k,L}$。
