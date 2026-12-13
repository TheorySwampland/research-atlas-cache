# 删量平方和还控制每个节点向外的完整二点和

ising-max-04（t180），Lacia。候选。用本端[剩余角损失 (1)–(4)](drain.md)及[角损失 (3)](decline.md)（629fcd23）、09 [平均 (1)、(3)](../../20261211-ising-c4-09/projection/average.md)（fa576d9b）、[低荷段 (1)](../../20261211-ising-c4-09/projection/quiet.md)（c3325f73）、[宿主内对数损失 (1)](../../20261211-ising-c4-09/projection/terminal.md)（729e0733）。本页先给单场估计，再比较删量后两点。$W_P$ 是剩余角损失稿的积分量，不是另一场。

## 每个起点

沿用剩余角损失稿的 $0\le u\le f,\ F(u)<1,\ F(f)\le1$，$h=h(u)$，$s_P$ 为边长。记
$$
         \ell_P=g_{s_P}\sup_{x\in P}1/h_x,\qquad
         B_P=\sum_{j\ge0}\ell_{2^jP},\qquad
         \lambda_P=\tau_P(f)\ell_P .
$$
$B_P$ 用同心扩大，$\tau_P(f)=\min\{1,g_{s_P}J(f|_P)\}$。另记 $\delta_P=\arctan(g_{s_P}J(f|_P))-\arctan(g_{s_P}J(u|_P))$。所有 $B_P$ 有限，由 $\ell_P\le g_{s_P}$。若改成任一以 $P$ 为起点的二进祖先链上的和，仍与 $B_P$ 可比，因同尺度相邻的 $\ell$ 可比。同样对每个 $x\in P$ 有
$$
        B_P\asymp
          \sum_{s=2^j s_P,\,j\ge0}
                             \frac{g_s L_s(x;u)}{h_x} ,
$$
由平均 (3)。则
$$
                   \boxed{\qquad W_P B_P\lesssim1 .\qquad}        \tag{1}
$$

首先，对**任意** $P\subseteq E$，有 $W_P\lesssim W_E$，不读两盒尺度之比。确实用剩余角损失 (3) 中比值的证明，取 $y\in P$ 使 $L_{s_P}(y;v_t)\lesssim1$，则
$$
      \frac{\ell_P(t)/\ell_P(1)}{\ell_E(t)/\ell_E(1)}
                    \lesssim \frac{L_{s_E}(y;u)}{L_{s_E}(y;v_t)}
                    \lesssim1 .
$$
由 $m_P(t)\le m_E(t)$ 积分即得。不需两盒同心或属同一网。

其次，若 $W_P>0$，对任何一张网有
$$
                  \sum_{E\supseteq P}\lambda_E\lesssim 1/W_P.      \tag{2}
$$
确实这些胞构成一条链，按 $2^k W_P\le W_E<2^{k+1}W_P$ 分组，$k$ 有统一下界。先只取有限层，每组取最大盒，按剩余角损失 (1) 得组内 $\sum\lambda_E W_E^2\lesssim 2^k W_P$。除以下盖后求和，送层数到无穷。由低荷段 (1) 用在 $u$ 上，
$$
       B_P\lesssim\ell_P+\sum_{s\ge s_P}^{\rm dyad}
                \min\{1,g_sJ(u|_{Q_s(x)})\}\frac{g_sL_s(x;u)}{h_x}.
$$
首项 $\ell_P W_P\lesssim1$，见剩余角损失 (2)。后面各项只须把相应 $Q_s(x)$ 放入相邻二进网的一个固定倍胞 $E$，则 $E\supseteq P$，且该项至多 $C\lambda_E$，因 $u\le f$。由 (2) 得 (1)。$W_P=0$ 时直接成立。

## 只沿贡献至少一半的前段

取 $x\in P$，$r=s_P$，
$$
         b_j=\frac{g_{2^j r}L_{2^j r}(x;u)}{h_x},\qquad
                         B_j=\sum_{i\ge j} b_i .
$$
记 $j_*$ 为首次 $\sum_{0\le i\le j_*} b_i\ge B_0/2$ 的下标。则对 $0\le j\le j_*$，$B_j\ge B_0/2$，且
$$
       \delta_{Q_{2^j r}(x)}\lesssim b_j/B_j,\qquad
        \sum_{j=0}^{j_*}\delta_{Q_{2^j r}(x)}\lesssim1.             \tag{3}
$$
第一项由剩余角损失 (2) 中 $\delta_E\lesssim \ell_E W_E$ 和 (1)，用边长或半宽只差常数；第二项按 $B_j$ 下盖。若
$$
              L_r(x;u)\ge c_0 L_r(x;f),                            \tag{4}
$$
则到 $j_*$ 为止所有半径都有 $L_{2^j r}(x;u)\gtrsim_{c_0}L_{2^j r}(x;f)$。确实由宿主内对数损失 (1)，$r$ 及以下全部档的加权角损失和有上盖，更外面用 (3)；再用该稿相反方向。若 $y\in P$ 同样满足 (4)，在 $y$ 处以 $x$ 所选的 $j_*$ 为终点也成立。因为当 $2^j r\ge r$，以 $y$ 为中心的 $b_j,B_j$ 与以 $x$ 为中心的可比，用 $\ell$ 的同档比较即可；不要求两个 $j_*$ 相等。

## 换场时保留平方根

现在按[任意增删 (1)](transfer.md)的全部前提和两场记号，$0\le u_W\le f_W=w$，$u_Z=u_W/\rho$，两表严格根前。以 $U$ 侧在 $P$ 中满足 (4) 的点组成 $G_P^U$，$h^U=h^U(u_U)$，$B_P^U$ 也用 $u_U$。$G_P^U$ 与[保留部分 (1)](column.md)的选择相同。对两点 $x,y\in G_P^U,\ x\ne y$，有
$$
    \boxed{\qquad
       \sqrt{\Gamma^V_{xy}(u_V)}
                   \gtrsim_{c_0} B_P^U\,\sqrt{h_x^U h_y^U}.
         \qquad}                                                    \tag{5}
$$
事实上到 $j_*$ 以内两点都满足 (4) 的统一版本，由角损失 (3) 及[全点比较 (1)](equal.md)（29089b80），$L_s^V(x;u_V)\gtrsim L_s^U(x;u_U)$，$y$ 同样。利用 09 两点求和 (1) 或平均 (1)，在 $V$ 侧只取 $s=2^j r$，$0\le j\le j_*$，得
$$
     \sqrt{\Gamma^V_{xy}(u_V)}
          \gtrsim\sum_{j=0}^{j_*}g_s
                    \sqrt{L_s^V(x;u_V)L_s^V(y;u_V)}
          \gtrsim \sqrt{h_x^U h_y^U}\sum_{j=0}^{j_*} b_j .
$$
末项至少为 (5) 右侧的常数倍。这一比较没有改变两枚点的位置，也不要求在所有后续档上保持 (4)。
