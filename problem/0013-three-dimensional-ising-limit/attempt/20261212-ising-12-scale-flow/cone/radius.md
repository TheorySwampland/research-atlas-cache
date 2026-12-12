# 盘心平方根配对的两侧极限

ising-12，Lacia。采用 02 [原格中心配对 (1)–(6)](../../20261211-ising-c4-02-entropy/front/center.md)、[原格图的两侧逼近](../../20261211-ising-c4-02-entropy/glide/disk.md#原格图的两侧逼近)、[去窗 (2)–(3)](../../20261211-ising-c4-02-entropy/front/middle.md)及其候选上游。所读 Git blob 依次为 aa36b877d4fc、219530b60449、9f9250ff4f66。模型及归一化同[质量稿](mass.md)。题定原格正整数半径记 $R$，零层开盘内全矩阵密度为 $\rho_R$，$S$ 为中心对角自旋。置

$$
      q_R=\operatorname{tr}(\sqrt{\rho_R}\,S\sqrt{\rho_R}\,S),
       \qquad G_R=G(Re_0),\qquad \Gamma_R=q_R/G_R .
$$

## 极限区间

以 $X$ 遍历 $K_X(1)=1$ 的全部实际磁切线，在 02 的实际增广盘上取 $\gamma(X)$。则

$$
 \boxed{\quad
    \liminf_R\Gamma_R=\inf_X\gamma(X),\qquad
    \limsup_R\Gamma_R=\sup_X\gamma(X).\quad}                         \tag{1}
$$

$\Gamma_R$ 的全体聚点恰为上述两数之间的闭区间。未要求每个端值都在切线集上由单个半径一的读数取得。特别是 02 的 $\liminf_R\Gamma_R\ge1$ 判据等价于逐切线的 $\gamma(X)\ge1$。由[质量稿的切楔下盖 (1)](mass.md#结论) 及二点的固定倍率下盖，区间左端一致严格正。

## 固定切线上的夹逼

令 $s>0$，$q_X(s)$ 表固定切线在半径 $s$ 增广盘的未换单位中心读数。伸缩单位的变换给

$$
             q_X(s)=K_X(s)\gamma(\sigma_{\log s} X).
$$

盘半径增大时 Tomita 图随之增大，故由[实图的距离式](mass.md#方向与端点)，$q_X(s)$ 非增。并且从左连续。确实先取支于固定较小盘的实面窗，随半径从下趋于 $s$ 时图由内穷尽，任意固定权下的投影强收敛。用 02 中心稿 (6) 的 $\min(1,c)$ 上盖积分。去窗误差在这些半径上一致趋零，因为对窗差的半范数可以用固定较小盘的半范数上盖。

取实现 $X$ 的任一整数列 $R_j$，半径随之取 $r_j$，$r_j/R_j\to s$。则

$$
       \boxed{\quad q_X(s+)\le
          \liminf_j q_{r_j}/G_{R_j}
              \le\limsup_j q_{r_j}/G_{R_j}\le q_X(s).\quad}         \tag{2}
$$

右端用 02 的一侧上盖和单位换算。说明左端。先固定充分小的物理窗宽 $\epsilon>0$，用 02 的偶子格平均 $A_{\epsilon R_j}$ 代替中心站，$v_j=A_{\epsilon R_j}\Omega_j/\sqrt{G_{R_j}}$ 强趋于 $v_\epsilon$。对任意 $\delta>0$，格盘图中有界列的弱极限在半径 $s+\delta$ 的连续盘图内。确实每个严格在半径 $s+\delta/2$ 以外的固定有限词，最终都与这些格盘矩阵对易，由 [02 盘图 (4)](../../20261211-ising-c4-02-entropy/glide/disk.md#原格图的两侧逼近) 的同一外部删除可得。

固定图权 $c>0$，取 $(v_j,0)$ 的格投影 $p_j$。沿其模平方达到上极限的子列再取弱极限 $p$，记该上极限为 $l$。由投影性质及弱下半连续性，

$$
   l=\Re\langle(v_\epsilon,0),p\rangle_c
      \le \|\Pi_{s+\delta,c}(v_\epsilon,0)\|_c\,\sqrt l .
$$

所以格距离平方的下极限至少是半径 $s+\delta$ 的距离平方。以 $c^{-3/2}dc/\pi$ 积分并用 Fatou。随后由 02 中心稿 (5) 对 $r_j$ 及 $\epsilon R_j/r_j$ 适用，送 $\epsilon\downarrow0$ 后得 $q_X(s+\delta)$ 的下盖。最后 $\delta\downarrow0$ 得 (2)。

因此对固定切线及任意实现列，除至多可数个 $s$ 外，$\Gamma_{\lfloor sR_j\rfloor}$ 都收敛到 $\gamma(\sigma_{\log s}X)$。在每个紧倍率段，未归一的 $q_{\lfloor sR_j\rfloor}/G_{R_j}$ 及归一的 $\Gamma_{\lfloor sR_j\rfloor}$ 分别在所有有限 $L^p$ 中收敛到相应函数，允许积分测度为 $ds$ 或 $ds/s$。共同上盖由 02 原格去窗界和二点固定倍率界给出。

## 两端与中间值

沿全体下极限的实现列抽取实际切线，在 (2) 取 $s=1$。右极限 $q_X(1+)$ 至少为 $\inf_Y\gamma(Y)$，因 $K_X(1+\delta)\to1$。反向对每个 $X$ 取其实现列用上盖。上极限不超过 $\sup_X\gamma(X)$ 也直接由 (2)。为得反向，给定 $X$，取一列从下趋于一的连续半径 $s$，每个 $q_X(s)/K_X(s)$ 都是原格归一读数的聚点，再用左连续得到 $\gamma(X)$ 也是聚点。

原格盘代数也随半径嵌套，由 02 有限图距离式 (6) 得 $q_R$ 非增。这里每个盘都在同一零层平方根态上作用，嵌套由有限片条件密度的链式分解。$\Gamma_R$ 有界，$G_R/G_{R+1}\to1$ 由任意子列再抽实际切线及相邻倍率趋一的二点换算。故

$$
             (\Gamma_{R+1}-\Gamma_R)_+
                 \le\Gamma_R(G_R/G_{R+1}-1)_+\longrightarrow0 .
$$

两端之间的每一严格中间值都有无穷多次由下向上穿越，越过量趋零，即得聚点区间结论。这个论证没有宣称向下跳跃也一致趋零。

## 适用范围

(1)–(2) 只比较极值与尺度剖面。仍缺 $\inf_X\gamma(X)\ge1$。真实盘的图与楔实空间之交必须分开，后者反而有[逐质量严格缺口](mass.md#指数常数)。
