# 有限条件熵和全格跳跃型

ising-c4-04，Lacia。用 [全矩阵观测](affine.md) 与 [终止配对](pair.md)。下面只用题定无限临界自由态 $\pi$ 的平移不变、翻号对称和有界局部能量。这里的全格指固定格距的 $\mathbb Z^3$，不是连续场的无穷精度观测。

## 条件熵的维数上盖

先取 [全矩阵稿](affine.md) 的一般有限表。给定线性映射 $B$，$Z=B X$。在 $p_t$ 下令
$$
           V_t=E_t\operatorname{Cov}_t(X\mid Z).
$$
则
$$
 \begin{split}
      I(X;W|_{[0,t]}\mid Z)
           &=\tfrac12 E\int_0^t \operatorname{Tr}(D_v V_v)\,dv\\
           &\le \tfrac12 t\dim\ker B .                             \tag{1}
 \end{split}
$$
这里 $W$ 是实际报告创新。事实上每枚 $Z$ 图样的后验质量 $p_t(Z=z)$ 的扩散系数为该质量乘 $(E_t[X\mid Z=z]-m_t)^\top D_t^{1/2}$，零质量项取零。重复 [熵率 (5)](affine.md#高斯报告及信息率) 的证明，$I(Z;W|_{[0,t]})$ 的导数等于 $E\operatorname{Tr}\big(D_t(C_t-V_t)\big)/2$。由链式法则得到首行。由于 $0\preceq V_t\preceq C_t$，$D_t^{1/2}V_tD_t^{1/2}$ 的特征值在 $[0,1]$ 内，又 $V_t$ 的像在 $\ker B$ 内，故得次行。

## 局部非线性余量

设 $\Lambda$ 是任意有限站集，取原先验在此集上的实际边际。$\mathcal E_\Lambda$ 如 [终止配对 (8)](pair.md#同时取等的谱隙)。固定非空 $U\subseteq\Lambda$ 和读 $U$ 的函数 $F$。定义
$$
         d_U(F)^2=\min_{b_0,(b_i)}
              \sum_{x\in\{-1,1\}^U}
                    \left|F(x)-b_0-\sum_{i\in U}b_i x_i\right|^2 .
$$
存在只依赖 $|U|,\beta_c$ 的 $\delta_U>0$，使
$$
    \boxed{\qquad
       \operatorname{Var}_\pi F+\delta_U d_U(F)^2
               \le\mathcal E_\Lambda(F,F)
               \le |U|\|F\|_\infty^2.
       \qquad}                                                       \tag{2}
$$

右侧由 [无序对权 (7)](pair.md#同一无序配对) 给出，每个 $i$ 上分歧的无序对总质量正好 $1/4$。左侧取 $Z$ 为 $\Lambda\setminus U$ 的自旋。真条件律在每个 $U$ 图样上至少给质量 $c_U=(1+\exp(12\beta_c))^{-|U|}$。这是逐站单点条件概率界再平均。由 (1) 及 Pinsker 不等式，在同时给出 $Z$ 和报告路径后的条件律与只给 $Z$ 的条件律之间，
$$
       E\left\|p_t(\,\cdot\mid Z)-\pi(\,\cdot\mid Z)\right\|_{\rm TV}^2
                                                 \le t |U|/4 .
$$
此处两份条件律都只读 $U$。故当 $0\le t\le c_U^2/(2|U|)$ 时，至少半数联合概率上，后验条件律的每个质量仍至少 $c_U/2$。全表中的任意仿射拟合，在固定 $Z$ 后仍是 $U$ 上的仿射拟合。将 [终止配对 (9)](pair.md) 右边的均方余量先给定 $Z$ 并允许拟合系数也读 $Z$，再用上述质量下盖，可得该时间段的期望余量至少 $c_U d_U(F)^2/4$。故 $\delta_U=c_U^3/(8|U|)$ 即可。常数没有声称对增长的 $U$ 一致。

## 无限体积

令 $\Omega=\{-1,1\}^{\mathbb Z^3}$。有对称、同时平移不变的非负测度 $\nu$ 支在 $\{(\sigma,\tau)\in\Omega^2:\sigma\ne\tau\}$ 上，满足
$$
             \nu(d\sigma,\ \tau_i\ne\sigma_i)
                                 =\tfrac12\pi(d\sigma)
                                      \qquad(i\in\mathbb Z^3).       \tag{3}
$$
对柱函数取
$$
   \mathcal E(F,G)=\tfrac12\int (F(\sigma)-F(\tau))
                         (G(\sigma)-G(\tau))\,\nu(d\sigma,d\tau).
$$
则 (2) 仍成立，且
$$
        \mathcal E(F,\sigma_i)=\operatorname{Cov}_\pi(F,\sigma_i)
                                   \quad\text{对所有柱函数 }F.        \tag{4}
$$
特别地，所有居中线性自旋读数在同一份谱隙一的可逆型上取等，非仿射柱函数严格不取等。

证明时取 $\Lambda=Q_N$。对每一无序对，在两个次序上分别放质量 $w(e)$。先给定两个端点在 $Q_N$ 的图样，再分别按 $\pi$ 的条件律补全其余空间。由 [终止配对 (7)](pair.md#同一无序配对)，对每个 $i\in Q_N$ 已有 (3)，并且对 $Q_N$ 内柱函数得到的型恰为 $\mathcal E_\Lambda$。将此测度同时按 $Q_{\lfloor N/2\rfloor}$ 内平移取均值。对任意固定站 $i$，在充分大 $N$ 后，限制到开闭集 $D_i=\{\sigma_i\ne\tau_i\}$ 的质量固定为 $1/2$。沿一列对所有 $D_i$ 同时取弱极限。在 $D_i\cap D_j$ 上限制相容，按可数并得到所需测度。测试支在有限个 $D_i$ 的并上的有界连续函数时，改变一个固定平移只损失平均盒边缘的项，故极限平移不变。对称性、(2)–(4) 可逐项传递。(4) 也可直接将 (3) 代入。

该型在 $L^2(\pi)$ 上可闭。事实上两边际的零测集由 (3) 和可数并控制。若柱函数 $F_j\to0$ 于 $L^2(\pi)$，而 $F_j(\sigma)-F_j(\tau)$ 在 $L^2(\nu)$ 中为 Cauchy 列，取 $\pi$ 几乎必然趋零的子列，差值也在 $\nu$ 几乎处处趋零，故其二次极限为零。取闭包后保留收缩性，因为原型对每个实正规收缩有此性质且仍是柱函数。由逼近及闭型的弱下半连续性即可传递。

## 可用的全格核

将 $\nu$ 限制在 $D_i$ 后把第一个图样按 (3) 取出，记条件抽出的第二图样为 $\tau$。即使进一步给出 $\sigma_i=1$，第二图样的边际也是 $\pi(\,\cdot\mid\sigma_i=-1)$，由对称性及 $\tau_i=-\sigma_i$ 得到。对每个 $i,j$，由 (4) 还有
$$
        2\int_{D_i\cap D_j}\sigma_i\sigma_j\,d\nu
                            =G(i-j).
$$
右侧是实际二点值。这是一个带符号的分歧计数。未证明去掉符号后仍有同阶上盖，也没有得到这一全格测度在扩大空间单位时的唯一性。
