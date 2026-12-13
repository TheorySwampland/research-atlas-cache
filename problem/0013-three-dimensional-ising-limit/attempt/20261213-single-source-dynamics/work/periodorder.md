# 任意固定周期最近邻的真实临界面二阶展开

## 1　结论

本页去掉[早先曲率稿 (1)](curvature.md)要求的**全部**镜面，也允许非零方向均值。固定任意周期 $m$，不必最小；需要时倍周期。取
$$
     J_j(x)=\beta_c+h+a_j+f_j(x),\qquad
     \sum_j a_j=0,\qquad \sum_{x\bmod m} f_j(x)=0\quad(j=1,2,3).
$$
令 $t=\max(\|a\|_\infty,\|f\|_\infty)$。$h_c$ 以正相自发磁化开始出现的下确界定义。用[差分稿 (5)–(7)](difference.md)的绝对可和二次型。则有 $\eta>0$，
$$
 \begin{split}
     h_c(a+f)-h_c(a)&=-\mathcal H(f)/6+O_m(t^{2+\eta}),\\
     \boxed{\quad h_c(a+f)&=-\mathcal H(a+f)/6+O_m(t^{2+\eta}) .\quad}
                                                                    \tag{1}
 \end{split}
$$
第一行只用纯临界格的[任意阶差分](difference.md)、t13s [全偶热首项 (1)–(2)](../../20261211-tangent-uniqueness/thermal/rank.md)、t16w [有序热差 (1)、(4)–(8)](../../20261211-conformal-locality/thermal-seam/thermal.md)及各自前提。第二行另用[长方相界 (1)](order.md)及[差分 (7)](difference.md)的无交叉项。这里和下文沿用这些输入的候选状态。对 $a=0$ 的证明不需解析分块。

证明比较**任意距离的真实磁二点**。把导数的高频部分先在小盒里作条件展式，再用大盒里有序外键导数的正性，给每项误差乘上同一个可能极小的外响应。积分用整周期环面，避免截断非零频率在边沿重新产生一次温度项。

## 2　对外键增量的定量读回

在有限图上选两枚外站 $u,v$，记
$$
   \Delta_J W=\operatorname{Cov}_J(W,\sigma_u\sigma_v),
         \qquad D_J=\Delta_J\varepsilon_o,\quad
                \varepsilon_o=\sigma_o\sigma_{o+e_1}.
$$
$\Delta_J$ 就是非负外键的右导数。中心 $o$ 周围 $Q_{2R}$ 为完整最近邻格，$u,v$ 都在其外，内键与 $\beta_c$ 差至多 $C t$，$t R^3$ 小。其余为任意零场铁磁外图。若翻号偶 $W$ 支在 $Q_l(o)$，$1\le l\ll R$，则
$$
 \left|\Delta_J W-L(W)D_J\right|
    \le C D_J\|W\|_\infty
           \left[\frac{(l/R)^\gamma}{p_l}
                           + \frac{t R^3}{p_R}\right] .             \tag{2}
$$
这里 $\gamma>0$ 为热秩一余项的指数，可减小。特别当 $D_J=0$ 时相应泛函也为零。

证明时先把 $Q_R$ 及相接键恢复临界，记星号。选半径 $R/4$ 的原格壁，纯条件预测将 $W-L(W)\varepsilon_o$ 送到这张壁。热秩一 (1) 对任意壁图样作外读数，故预测减去纯均值后的上确界至多
$C\|W\|_\infty(p_R/p_l)(l/R)^\gamma$。条件核不读外键，给壁后可作同样替换再对外键求导。由有序热差 (1)，$\Delta_* $ 在这张壁上的总变差至多 $C b_R$，且 $D_*\asymp b_R p_R$。这给第一项。

说明从星号放回的误差。取有序热差 (4) 的两份副本、一致域和分歧域的 FK 记录。先给定域标及实键，积分独立簇符号。带外标的 $W(\sigma)-W(\tau)$ 给出同一张记录上的有号函数，范数至多 $C\|W\|_\infty$，若两外簇没有各自命中 $Q_{R/3}$ 则为零。该命中事件在星号图上的外标质量至多 $C b_R$，正是该稿 (6)–(8) 证明中对 $B_s$ 的上盖及分离覆盒估计；这里用命中质量本身，不以有号总变差反推它。也可只用该证明中心处 $s=\lfloor cR\rfloor$ 的 $B_s$ 上盖，因 $l/R\to0$。实际与星号记录逐项的密度比为 $\exp[O(tR^3)]$，由[各向异性稿 (5)](anisotropy.md)的局部比较。故两图的 $\Delta W$ 差至多 $C tR^3 b_R\|W\|_\infty$。同时 $D_J/D_*$ 在同一倍比内，由正事件直接得到，零时同时为零。用 $|L(W)|\le C\|W\|_\infty/p_l$ 即证 (2)。

## 3　只展开微扰的非零频率导数

写 $f=t f^0$，$a=t a^0$，$0\le z\le1$。本节取插值
$$
           J(z)=\beta_c\mathbf1+t a^0+zt f^0+h(z)\mathbf1,\qquad
                          |h(z)|\le C t.
$$
先固定 $z$，记 $b=h(z)/t$。按[差分稿](difference.md)，在零均值周期空间解 $\Delta_{\rm lat}^k u_j=f_j^0$，定义
$$
  F_x=\sum_j u_j(x)\Delta_{\rm lat}^k e_j(x),\quad
  C_y=\sum_j (a_j^0+b)e_j(y),\quad
  M_y=C_y+zF_y ,
$$
其中 $e_j(y)=\sigma_y\sigma_{y+e_j^{\rm ax}}-\mu(\sigma_y\sigma_{y+e_j^{\rm ax}})$，$\mu$ 为题定临界态。$F_x$ 的纯外预测是 $O_{m,k}(l^{-2k}p_l)$。总作用相对临界为 $t\sum M_y$，在局部条件权中也成立，因而对外改变只需考察碰到局部盒的项。

在一个完整周期胞 $P$ 中固定一点 $o$，$D_J$ 用此点，$x\in P$。两外端距该胞均大于 $3R$。下面证明一致的
$$
       \Delta_J F_x
           =D_J\left[t\sum_y L(F_x M_y)+O_m(t^{1+\delta})\right] .   \tag{3}
$$
$R=\lfloor t^{-\alpha}\rfloor$，可固定 $\alpha=1/12$。取小盒半宽 $l=\lfloor t^{-\lambda}\rfloor$，$0<\lambda\ll\alpha$ 待选，最后定 $k$。外键不碰小盒，故可先将 $F_x$ 对小盒外原自旋作**实际**条件预测再作用 $\Delta_J$。令 $U$ 为碰到小盒的 $M_y$ 之和，碰到指选定的固定宽度支撑盒有交集。纯给壁核记为 $Q$。有限盒 Taylor 给
$$
 E_J(F_x\mid\text{盒外})=QF_x+t W_x+E_x,\quad
 W_x=Q(F_x U)-(QF_x)(QU),\qquad
       \|W_x\|_\infty\le C l^3,\quad \|E_x\|_\infty\le C t^2 l^6 .
$$
求导时 $a^0,b,z$ 固定，只对局部共同幅度求导。全部读数支在半径 $2l$ 内。由 (2) 和 $|L(V)|\le C l^2\|V\|_\infty$，除去共同 $D_J$ 后，第一项与末项费用至多
$C(l^{2-2k}+t^2 l^8)$。中项将 $\Delta_J W_x$ 换为 $D_J L(W_x)$，包括外乘 $t$ 的误差至多
$$
        C t l^3 [ l^2(l/R)^\gamma+tR^5 ] .
$$
$D_J=0$ 时用原乘法式。$L$ 可对任何固定盒的纯外预测前后作相同替换，由[热协向量 (4)](thermal.md)的远键比。因此
$$
     L(W_x)=\sum_y L(F_x M_y)+O(l^{5-2k}).
$$
确实 $QF_x\,QU$ 一项付 $C l^{5-2k}$，被截去的远端在二幂距离 $s$ 先对 $F_x$ 作半径 $c s$ 的纯预测，再取热荷，计数给 $C s^{5-2k}$。所有和逐项绝对可加。

先定 $\lambda$ 使 $8\lambda<1$、$5\lambda<(\alpha-\lambda)\gamma$、$3\lambda+5\alpha<1$，再取 $(2k-2)\lambda>1$ 且 $2k>5$，即得 (3) 的严格幂。系数上界可依赖 $m,k$，对有界的表一致。

在整个 $P$ 中用**同一个** $D_J$ 求和。$\sum_y L(F_x C_y)$ 按 $x$ 平均为零，因固定相对位移以后的唯一相位系数 $u_j(x)$ 均值为零。余项按差分稿 (7) 的非零频率抵消计算得
$$
 \begin{split}
  \sum_{x\in P}\Delta_J F_x
    &=m^3 D_J\left[t z\mathcal H(f^0)+O_m(t^{1+\delta})\right],\\
  \sum_{x\in P,j}\Delta_J e_j(x)
    &=m^3 D_J\left[3+O_m(t^{\delta})\right].                        \tag{4}
 \end{split}
$$
第二行直接由 (2) 取固定 $l$，必要时缩小 $\delta$。高次差分没有改变 $\mathcal H$，非零频率上的两个差分乘子精确抵消方程的两个逆乘子。

## 4　环面上从头积分到尾

对任意 $|h_0|\le C t$，取两条从同一齐次长方模型出发的路
$$
          h_\pm(z)=h_0-z^2\mathcal H(f)/6\ \pm K z t^{2+\delta}.
$$
取周期为 $m$ 的充分大整数倍的立方环面，边长 $N\gg R$，全部胞按给定方向平铺。环面上分部求和精确。对任意磁端 $u,v$，其二点 $G_z$ 的导数恰为
$$
               \sum_P\left[t\sum_{x\in P}\Delta_J F_x+
                         h_\pm'(z)\sum_{x\in P,j}\Delta_J e_j(x)\right].
$$
由 (4)，取 $K$ 充分大，远胞逐胞在正路非负、负路非正。近胞共 $O_m(R^3)$ 枚。每枚原键 $A$ 都有
$0\le\Delta_J A\le E_J(A\sigma_u\sigma_v)\le G_z/E_J A\le C G_z$，由 GKS 及正键下界。$F_x$ 为有限个原键的有界线性组合，故积分得
$$
        G_{+,1}^{(N)}(u,v)\ge e^{-C_m tR^3}G_0^{(N)}(u,v),\qquad
        G_{-,1}^{(N)}(u,v)\le e^{ C_m tR^3}G_0^{(N)}(u,v).          \tag{5}
$$
没有关于外端距离的损失。对每个 $t$ 先送 $N\to\infty$。

若起点在真实相界之下，则起点自由磁化率有限，零场态唯一，由[周期射线的临界点](periodic.md)（该节不需镜面）及沿射线严格夹住。环面起点收敛到该态。负路终点的自由二点由 GKS 在每个固定内盒受环面二点上盖，故其自由磁化率有限。按同一有限集判据，没有自发磁化。若起点在相界之上，则起点自由磁化率发散，否则同一判据给出矛盾。正路终点若在其相界之下，环面终点收敛到可和态；由 (5) 又会使起点自由二点可和，亦矛盾。这里全程无需在临界断言环面与自由极限相同。

从两侧令 $h_0\to h_c(a)$，GKS 给 $|h_c(a)|\le t$，即得 (1) 第一行。第二行由第 1 节所列输入给出。结合[曲率稿 (2)](curvature.md)及[裸点比较](atomic.md)，全部固定周期改键在真实相界上也可使用其扩大窗口。本页的阈值证明没有借用此推论。

## 5　一个可用的区别

(3) 为远端**单次正外键**给出线性相对展开，连任意小的导数都能作分母。它的系数提取了 $\mathcal H$。若读数换成[真实周期响应](periodresponse.md)中的多磁点并减立方平均，则热系数消失，留下的是 $\mathcal J$。两份系数来自同一对 $F_x F_y$ 的不同投影。这个区别允许现在对周期实验取真实临界点，同时也解释了为什么调温不能强制所有形状响应为零。
