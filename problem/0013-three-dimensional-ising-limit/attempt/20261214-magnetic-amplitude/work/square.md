# 不输入磁维数的平方半径比较

记 $G(r)=E\sigma_0\sigma_{\lfloor r\rfloor e_1}$。用 C、Ising I 和[原格磁点恢复][point]的候选前件，有
$$
             G(R)=(k+o(1)) Z_R^2,\qquad k>0 .                       \tag{1}
$$
确实分离紧集上原格二点换算到轴距一单位有共同平移模，极限由窗积分唯一识别。也可全篇将 $G(R)$ 换成[分离双窗的协方差](step.md)，免掉点恢复。我们关心同一原格上的一个无量纲数
$$
                       J(R)=G(R^2)/G(R)^2 .
$$
对纯幂主项 $G(R)\sim C R^{-2\Delta}$，$J(R)$ 趋于 $1/C$。

## 无重数限制

设 $t=\log R$，$D(t)=\log G(e^t)+2\Delta t$，$H(t)=\log J(e^t)$。只用 C 给的 $D(t)=o(t)$，就有
$$
 \boxed{\displaystyle
       D(t)=-\sum_{i\ge0} 2^{-i-1}H(2^i t).}                       \tag{2}
$$
这是 $H(t)=D(2t)-2D(t)$ 的反向望远镜，末端 $2^{-k}D(2^kt)\to0$。不预设绝对可和。于是

* $J(R)$ 有正有限极限等价于纯幂。若 $\log J(e^t)$ 在 $t\ge T$ 距常数 $h$ 至多 $\epsilon$，则 $D(t)$ 在同一半轴距 $-h$ 至多 $\epsilon$。
* 对任一 $R_*>1$，若 $R=R_*^{2^j}$ 上 $c\le J(R)\le C$，就有同一列 $C^{-1}\le R^{2\Delta}G(R)\le c^{-1}$。每个单边比较可分别使用。常数的单边方向因 (2) 的负号反转。

因此在[边际重数不超过二](plane.md)的条件下，
$$
  \boxed{\displaystyle
       \text{纯幂}\quad\Longleftrightarrow\quad
       \exists R_*>1,\quad
          0<\inf_j J(R_*^{2^j})\le\sup_j J(R_*^{2^j})<\infty.}      \tag{3}
$$
特别可先固定 $R_*=2$，只取格距 $2^{-2^j}$。不需要相邻比的误差可和，或预先看到幂指数。若用 (1) 的协方差替换，第二行中的 $R_*$ 取充分大，保证初段的双窗不漏格点。

## 四次对数检验的有限值分支

使用[横面稿 (1)–(8)](layer.md)的候选前件。若 $\liminf (\log n)^4 n^4 S_D(n)<\infty$，不再限边际重数，则
$$
                    D(t)=2\beta\log t+o(\log t),
\qquad D(\lambda t)-D(t)=2\beta\log\lambda+o(1)                     \tag{4}
$$
正紧倍率上一致。快支取 $\beta=0$，其余取 $\beta=-2c(u)/C(u,u,u)$。确实慢支必有 $x_j=b u/j+o(1/j)$，把[有限阶归约 (2)](jet.md)的部分和限于从 $j$ 到 $\lfloor\lambda j\rfloor$，每步 $o(1/j)$ 在该段上一致给 $o(1)$。任意半径用倍率比补齐。由 (4) 得
$$
             J(R)\, R^{2\Delta}G(R)
                         \ \longrightarrow\ 2^{2\beta}.           \tag{5}
$$
这一步保留了可能比 $\log\log R$ 更慢的修正。

在这一支，若 (3) 的双侧界加强为沿同一稀疏列 $J$ 有正有限极限，就能去掉重数限制。事实上 (2) 给出 $D(2^j\log R_*)$ 的有限极限，故 $\beta=0$，再用 (4) 的一致性去掉间隙。尚未取得实际模型上 $J$ 的相应上、下界。

[point]: ../../20261212-ising-trace-ward/pin.md
