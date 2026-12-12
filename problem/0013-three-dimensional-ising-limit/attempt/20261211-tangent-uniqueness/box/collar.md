# 贴在已知平面上的薄层没有独立的远程信息

对原三维临界格及[分区稿](sector.md)的输入，记 $I(V;U\mid C)$ 为自旋记录间的条件互信息。这里集合记号也表示其上的全部微观自旋，信息量用自然对数。设 $A$ 为半径 $aR$ 的立方，$B$ 在距 $A$ 至少 $dR$ 的外面，$a,d>0$ 固定。$D_h$ 是厚度 $h$ 的外附层。则
$$
       \lim_{\eta\downarrow0}\limsup_{R\to\infty}
       \sup_{1\le h\le\eta R} I(D_h;B\mid A)=0 .                      \tag{1}
$$
也可以 $A$ 为立方的整个外部，$B$ 在内侧，向内附层。局部证明只要所动立方表面有固定正比例的完整缓冲，适用于无限自由格及有限自由盒。下文的每次微观条件化均允许已知区域接触所加薄层。结论覆盖**每个**预定半径。

## 有背景时的条件信息费用

由[任意实场下的交叉比 (3)](posterior.md)，若 $V$ 在半宽 $l$ 的小盒内，$U$ 距它至少 $r\gg l$，在给定其余任意部分自旋后，
$$
         I(V;U\mid C)\le C_0(g_r/g_l)^2
                       \le C_1(l/r)^{1+2\delta}.                     \tag{2}
$$
因后验相对密度与一之差至多 $C g_r/g_l$，可用卡方散度上盖。这个估计对每个条件值成立。距两端为正的固定形状还有共同对数密度界，即条件相对密度上下有严格正常数。按有限个小片分组即可。对无限记录可先看有限子记录、再用递增资料的条件概率收敛。

## 用半空间代替局部的已知部分

考虑坐标半空间 $H=\{i_1\le0\}$ 和它上方的薄片
$$
             T_h=\{1\le i_1\le h,\ |i_\perp|_\infty\le lR\}.
$$
固定 $l,m>0$，$h<mR/2$。取截断盒
$$
      Q=\{|i_1|\le 2mR,\ |i_\perp|_\infty\le(l+2m)R\},
      \qquad C=H\cap Q,\qquad E=Q^c.
$$
写 $\Gamma$ 为内盒 $\{|i_1|\le mR,\ |i_\perp|_\infty\le(l+m)R\}$ 的内顶点边界中 $i_1>0$ 的部分。所有半径取整数部。要证明
$$
                 I(T_h;E\mid C)\le I(T_h;\Gamma\mid C)=o(1)          \tag{3}
$$
于 $h/R\to0$。为使用平移转移，先在无限长、有限自由横截面的柱上计算，横截面任意大且包含所有局部盒。$I(T_h;E\mid C)$ 的上盖是因为 $C,\Gamma$ 已把 $T_h$ 和 $E$ 完全分开。

令 $H'=H\setminus C$。在给定每个 $C$ 后有 Markov 链 $T_h\to\Gamma\to H'$，且 $\Gamma$ 与 $H'$ 距离至少 $mR-O(1)$。所以 $P(H'\in\cdot\mid\Gamma,C)\ge c\,P(H'\in\cdot\mid C)$，其中 $c>0$ 只依形状。这正是 (2) 后的条件相对密度下界。把该核以概率 $c$ 换成与 $\Gamma$ 无关的这一公共部分，以概率 $1-c$ 用余核。连同独立选择的标志一起报告，再用数据处理得
$$
       I(T_h;H'\mid C)\le (1-c)I(T_h;\Gamma\mid C).
$$
链式法则及给定 $C,\Gamma$ 后的独立性遂给
$$
                     c I(T_h;\Gamma\mid C)\le I(T_h;\Gamma\mid H).   \tag{4}
$$
这里若只用数据处理而失去严格因子，就不能把半空间截断后的资料缺口吸收。

## 接触棱与反射

固定很小的 $\rho>0$，先取 $h/R\ll \rho\ll m$。在 $\Gamma$ 上离 $H$ 不到 $\rho R$ 的部分由 $O_{l,m}(\rho^{-1})$ 片宽 $O(\rho R)$ 的小盒覆盖，且它们离 $T_h$ 至少 $mR-O(1)$。按 (2) 和链式法则，这部分即使放在其余部分之后读，也只花 $C_{l,m}\rho^{2\delta}$。记余下记录为 $F$，$H_j=\{i_1\le j\}$。则
$$
 I(T_h;F\mid H)\le I(H_h;F\mid H)
       \le C_{l,m,\rho}\int\|k_h-k_0\|_{L^2(P_F)}^2\,dP,             \tag{5}
$$
其中 $k_j(\xi)=P(F=\xi\mid H_j)/P(F=\xi)$。第二步用 $k_0$ 的统一正下界及条件卡方散度。右端积分等于
$$
      \sum_i\Big(\|\mathbb E[f_i(F)\mid H_h]\|_2^2
                 -\|\mathbb E[f_i(F)\mid H]\|_2^2\Big)
$$
其中 $(f_i)$ 是整份 $F$ 记录的 $L^2(P_F)$ 任一实正交归一基。令 $a=\lfloor\rho R/2\rfloor$。由于有限横截面柱的层过程是平稳可逆 Markov 链，给定过去只须当前一层，若 $K$ 是其转移算子，$u_i=\mathbb E[f_i(F)\mid H_a]$ 视为第 $a$ 层函数，则两项分别是 $\|K^{a-h}u_i\|^2$、$\|K^a u_i\|^2$。平稳可逆性也可直接把相邻层的相互作用和两层各一半的内部作用指数化成正项对称矩阵，再以最大特征向量作 Markov 归一。对谱值 $-1\le z\le1$ 用
$$
                  0\le z^{2(a-h)}-z^{2a}\le C h/a,\qquad h\le a/2.
$$
最后 $\sum_i\|u_i\|^2=\int\|k_a\|_{L^2(P_F)}^2dP\le C_{l,m,\rho}$，仍由固定正距的相对密度界。这使所有维数同时通过 (5)。综上
$$
          I(T_h;\Gamma\mid C)
              \le C_{l,m}\rho^{2\delta}+C_{l,m,\rho}h/R.
$$
先取 $h/R\to0$ 再令 $\rho\downarrow0$，即为 (3)。

固定 $R$ 后作自由柱耗尽，$T_h,\Gamma,C$ 全是有限记录，其信息量直接收敛。对有限自由盒，要求 $Q$ 还有固定比例的完整缓冲。给定 $C,\Gamma$ 后 $T_h$ 的条件核与无限格完全相同，而 $(C,\Gamma)$ 的联合律相对无限格有一致密度上界，见[局部边际比较](posterior.md)。因此
$$
 I_{\rm box}(T_h;\Gamma\mid C)
  \le \mathbb E_{\rm box} D_{\rm KL}\big(P_\infty(T_h\mid C,\Gamma)
                                                \Vert P_\infty(T_h\mid C)\big)
  \le C_* I_\infty(T_h;\Gamma\mid C).
$$
首式用条件相对熵在真实边际处最小。这一步还允许宿主外部有任意边界图样，或离 $Q$ 有正比例距离的场。

## 立方面的合并

固定小 $\lambda>0$，取 $h/R\ll\lambda$。每面保留离原棱至少 $\lambda R$ 的整块中部，取对应的厚 $h$ 片，暂把棱角余项留到最后。每个中部只作一次 (3)，取 $l=a-\lambda$ 和充分小的 $m>0$，例如 $m<\min(\lambda/10,d/10)$，并使 $Q$ 在宿主中还有正比例缓冲。局部坐标朝向新增一侧，平移至该面。$C\subset A$，且 $A\setminus C$、$B$ 和其他五面保留片都在 $E$ 内。于是即使已经给定先读的若干中部片 $P$，
$$
         I(T_h;B\mid A,P)
          \le I(T_h;B,A\setminus C,P\mid C)\le I(T_h;E\mid C).
$$
此处使用整块中部，因而没有先读的相邻小片紧贴当前小片。六个中部在 $h/R\to0$ 后的费用均消失。余下棱角包含在 $O_a(\lambda^{-1})$ 枚半径 $O(\lambda R)$ 小盒中，每个离 $B$ 仍有固定宏观距离。逐个用 (2)，最后总费用至多 $C_{a,d}\lambda^{2\delta}$。再令 $\lambda\downarrow0$ 得 (1)。若以整个外部为 $A$，只需反转各面的法向，局部形状完全相同。
