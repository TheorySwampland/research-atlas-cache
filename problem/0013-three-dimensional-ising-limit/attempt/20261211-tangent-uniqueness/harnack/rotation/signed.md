# 有号近底态和稀有记录

采用[二次位置底态 (1)–(4)](ground.md)、[记录平均 (1)–(6)](record.md)、[椭圆标记传递](elliptic.md)、[梯度商 (1)–(6)](quotient.md)及其候选输入。记 $B=D^*\rho D$，$\rho=1+|y|^2$，$\lambda$ 是非真空谱底，$g$ 是固定正磁窗 $h$ 所选的单位底态，$P$ 为其投影，$P_0$ 为常数投影。允许切线随序列改变。

## 结论

若 $v_n$ 为实中心化单位向量，$v_n\perp g_n$，$\|(B_n-\lambda_n)v_n\|_2\to0$，则
$$
   \boxed{\quad
      \int\rho |D v_n|d\mu_n\to0,\qquad
               \|v_n\|_{L^q(\pi_n)}\to0\quad(1\le q<2).
        \quad}                                                        \tag{1}
$$
未假定梯度定号或原平方一致可积。因此对任意 $p>2$，包括 $p=\infty$，
$$
    \boxed{\quad
     \sup_X\left\|e^{t\lambda_X}(e^{-tB_X}-P_{0,X})-P_X
               \right\|_{L^p(\pi_X)\to L^2(\pi_X)}
                                  \longrightarrow0 .\quad}           \tag{2}
$$
若 $L^2\to L^2$ 无同样结论，(1) 迫使正交近底态的二次质量全部集中在概率趋零的记录上。这里仍未排除这种集中。

## 有上截断时的低谱

先固定切线，取 $f_N=1+\min(N,|y|)^2$，$K_{f_N}$ 为椭圆标记算子。对满足 $\sqrt{f_N} V_N\to\sqrt\rho V$ 于 $L^2(\mu)$ 的任意标记型域序列，
$$
          \liminf_{N\to\infty}\mathfrak h_{f_N}(V_N)
                                  \ge \lambda\|V\|_\rho^2 .          \tag{3}
$$
虽每一份有界速度可有更低的谱，但它们不能在如此强收敛的向量上保留低谱质量。确实对 $\epsilon>0$、$0\le M<\infty$ 和 $|W_N|\le M$，
$$
  \|\mathbf1_{[0,\lambda-\epsilon]}(K_{f_N})W_N\|_{f_N}
       \le M e^{t(\lambda-\epsilon)}\|e^{-tK_{f_N}}1\|_{f_N}.
$$
由 $1=D h$、梯度交织及递增型极限，末个范数的极限为
$\|\sqrt B e^{-tB} h\|_2\le e^{-t\lambda}\|\sqrt B h\|_2$。先送 $N\to\infty$ 再送 $t\to\infty$，得低谱质量消失。一般 $V$ 取任意固定截幅 $W$，有 $\sqrt{f_N}W\to \sqrt\rho W$；令截幅逐渐增大，借假设的强收敛即可转给 $V_N$。谱定理给 (3)。

## 两分量方向

仍先固定切线和 $v$。在有上截断的空间取
$$
       G_N=D e^{-B_{f_N}}g,\qquad V_N=D e^{-B_{f_N}}v,\qquad
       W_N=(G_N^2+V_N^2)^{1/2},\qquad
       U_N=(G_N,V_N)/W_N .
$$
零分母处置零，$G_N\ge0$ 由保正传递。$U_N$ 是实二维向量。略去 $N$，取任一位置 $y$ 与记录导数位置 $z$，记
$$
    J_{yz}=\mathbf1_{W_y>0}
           \left( |D_z G_y|^2+|D_z V_y|^2-|D_z W_y|^2\right)\ge0 .
$$
在 $W_y>0$ 处等于 $W_y^2|D_z U_y|^2$，此式按商法则点态解释。由[梯度商 (1)](quotient.md)，
$$
 \begin{split}
   E\iint f_y f_z \big[J_{yz}
                      +k W_y W_z |U_y-U_z|^2\big] M_y M_z
       &=\mathfrak h_f(G)+\mathfrak h_f(V)-\mathfrak h_f(W).
 \end{split}                                                        \tag{4}
$$
有界时势完全消去，跳部分是欧氏距离平方的恒等式，记录部分用链式和零集局部性。一般情形先将 $(G,V)$ 径向截断至半径 $m$ 再送 $m\to\infty$，这是收缩，故各分量和长度在型中强收敛，用无势差分的二次积分传递即可。式 (4) 不要求 $U_N$ 在零点无截断入域。

将 $G_N,V_N,W_N$ 的 $N\to\infty$ 极限分别记为 $G,V,W$，即把 $B_f$ 换为 $B$。由[记录平均末节](record.md)，三份都在乘 $\sqrt f$ 后强收敛，末个用长度的收缩性。前两项型值极限分别为 $\|B e^{-B}g\|_2^2$ 和 $\|B e^{-B}v\|_2^2$。对第三项用 (3)，所以 (4) 左侧的上极限至多
$$
              \langle B e^{-B}v,(B-\lambda)e^{-B}v\rangle
                    \le C\|(B-\lambda)v\|_2 .
$$
$g$ 的本征项精确抵消。

在 (4) 左侧使用 $l_\delta(G_N)U_N$。其在 $G_N\ge0$ 的半平面是一枚有界 Lipschitz 向量函数，因 $l_\delta(G_N)\le C_\delta W_N$。如[梯度商 (6)](quotient.md)中分拆，$\mathcal G_f(l_\delta(G_N)U_N)$ 至多为 $2\mathcal G_f(l_\delta(G_N))$ 加 (4) 左侧乘 $C_\delta$。第一项利用 $g$ 本征和该稿 (3)–(4)。固定 $\delta$，按[记录平均末节](record.md)先在同一切线上撤去 $N$，再沿切线序列选 $\delta_n\downarrow0$。于是 $l_{\delta_n}(G)$ 和 $l_{\delta_n}(G)U$ 的 $\mathcal G_\rho$ 都趋零。

## 读出两份系数

由[记录平均 (1)](record.md)，$l_{\delta_n}(G)$ 在 $L^2(\rho\mu)$ 中趋近某个确定数，按子列可令此数收敛。极限只能为一，因为
$$
             \int \rho G\,d\mu
                    =\lambda e^{-\lambda}\langle g,h\rangle\ge c>0 ,
                 \qquad \|G\|_\rho\le C .
$$
若极限小于一，则 $G$ 在这些有限测度中趋零，违背上式。故可再取子列使 $U$ 在 $L^2(\rho\mu)$ 中趋近固定二维向量 $(a,b)$。这里 $U$ 表 $N$ 已撤去的方向。

另一方面
$$
                \int\rho V\,d\mu=\langle B e^{-B}v,h\rangle\to0 .
$$
确实 $B e^{-B}v=\lambda e^{-\lambda}v+o_{L^2}(1)$。固定 $t$，$\langle v,e^{t\lambda}e^{-tB} h\rangle-\langle v,h\rangle\to0$，因为 $v$ 的本征余量趋零。再令 $t\to\infty$，由[底态稿 (2)](ground.md)的一致收敛及 $v\perp g$ 得结论。由于 $\|W\|_\rho\le C$，$\int\rho W\,d\mu\ge\int\rho G\,d\mu\ge c$，上式等价于第二方向系数 $b=0$。于是
$$
               \int\rho |V|\,d\mu\le
                            \|W\|_\rho\,\|U_2\|_\rho\to0 .
$$
$V-e^{-\lambda}Dv\to0$ 于 $L^2(\rho\mu)$，故 (1) 的首项成立。推导对任意子列均可用。

对 $v_n$ 的任意固定高度 $k$ 截断再中心化，用[底态稿 (4)](ground.md)。因截断有界，结论为其二次范数趋零。原均值为零且 $\|v_n\|_2=1$，截断前后一次误差至多 $1/k$，故先送 $n$ 后送 $k$ 得 $\|v_n\|_1\to0$。插值即证 (1)。

## 算子范数

令 $Q_{X,\delta}=\mathbf1_{(\lambda_X,\lambda_X+\delta]}(B_X)$。由 (1)，对任意 $1\le q<2$ 有
$$
               \sup_X \|Q_{X,\delta}\|_{2\to q}\to0
                               \quad(\delta\downarrow0).
$$
否则在其像中取一列单位向量即矛盾，复值分量分开即可。由对偶得 $L^p\to L^2$ 版本，$1/p+1/q=1$。高于此谱段时移去底能的热半群收缩率至多 $e^{-\delta t}$，$L^p$ 单位球包含于 $L^2$ 单位球。先取小 $\delta$，再送 $t\to\infty$ 即得 (2)。
