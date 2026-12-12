# 两张格共用二值仪器时不损失倍率

[字典序稿 (2)](lex.md)在倍率 $k$ 很大时的因子，与粗站和一整胞细站对同一磁远端的相对响应有关。下面有两种消除办法。第一种使两张阵列的坐标数和每个坐标的磁单位都相同。第二种只在粗站上加一枚观测叶，保留字典序的简化。在两种做法里，原自旋均按各自真正方差单位作正负场倾斜。观测只是选取输运对象，不改变任何原格先验。

## 完全同权的二值差

采用[原格稿](mesh.md)的 $R,S=kR$，记 $u_R,u_S$ 为磁密度归一因子，$u_P\asymp1/g_P$。对每个细胞 $j$ 记 $i=i(j)$ 为相应粗胞，取
$$
     U=\max(u_R,u_S),\quad
     \Pr(A_j=e\mid\sigma)=\tfrac12(1+e\,\sigma_i u_R/U),\quad
     \Pr(B_j=e\mid\tau)=\tfrac12(1+e\,\tau_j u_S/U) .                \tag{1}
$$
$e=\pm1$。所有观测给定两张原图后独立。两端观测的边际有原坐标的 Holley 次序，直接保留自旋的情形可由逼近得到。置 $Z_j=A_j-B_j$，$D$ 为单位盒中的完整粗胞并集，$j$ 只取 $D$ 中的细胞。以 $U/S^3$ 为每个坐标的绝对费用权，定义
$$
 \begin{split}
     W(R,k)&=W_1(\mathcal L_+Z,\mathcal L_-Z),\\
     M(R,k)&=\frac{U}{S^3}\sum_j(E_+-E_-)(A_j+B_j),\\
     I^\circ(R,k)&=(M(R,k)-W(R,k))/4 .
 \end{split}                                                        \tag{2}
$$
$M$ 正是两层真实磁化增加量之和，取两层共同正窗 $f$ 倾斜时有 $c_f\le M\le C_f$。$I^\circ$ 是[图割定理 (7)](cut.md)中真实的最优同翻量，权为 $U/S^3$。常数与 $k$ 无关，不再有只取每组一枚细站所致的 $g_S/g_R$ 因子。

对每个 $\delta>0$，有
$$
   \boxed{\quad
      I^\circ(R,k)\le C_\delta\exp\left[-c_\delta
        \int_1^R\mathbf1_{\{d(\mu_t,\mu_{kt})\ge\delta\}}\frac{dt}{t}\right].
    \quad}                                                          \tag{3}
$$
为证，在每一端按其自身条件分布补回原场和仪器。对两份观测作保序耦合，不对补回的原场要求任何次序。每粗胞的两份初值为
$$
              U k^{-3}\sum_{j\in i} A_j,\qquad U k^{-3}\sum_{j\in i} B_j.
$$
给定原场，条件均值恰为完整的粗胞磁场读数，独立噪声的方差至多 $U^2/k^3$。滑动幂给
$$
           U/k^{3/2}\le C u_R,\qquad
           U/k^{3/2}\le C u_S g_k .
$$
这就给出[固定倍率树 (5)](tree.md)的初始两项。把仪器写成局部独立噪声，翻号时相应私有随机数也翻号，投影时将本层私有噪声和本层场作为一组。远端系数仍都是一，分离读数按各自私有噪声平均，初始两阶上盖也保持。光滑末端积分中新增的独立噪声均方根至多 $C U/S^{3/2}\le C R^{b-3/2}$。故[原格稿](mesh.md)的平滑与分支逐步适用。粗胞中两份正差质量的较小者至少支付全部已发生的同翻，按真实密度有因子二，得到 (3)。

若希望免去 (1) 中两层哪一层更大的选择，可同时把 $U$ 放大任意固定倍。还可用任意 $U\ge\max(u_R,u_S)$，只要 $U/k^{3/2}\le C\min(u_R,u_S g_k)$。

## 一枚粗站观测叶

第二种方案在每个粗站只取
$$
        \Pr(A_i=e\mid\sigma)=\tfrac12(1+\theta e\sigma_i),\qquad
        \theta=\min(1,g_S/(g_R g_k)).
$$
细格直接取全部 $\tau_j$。取[字典序稿 (1)](lex.md)的 $L$，其中粗变量换成 $(A_i+1)/2$，细胞质量不变，所得量记作 $L_\theta$。所以只要求粗叶有序，在粗叶未动的地方按细正变化收费。在比较树中粗叶的真实单位为 $u_R/\theta$，因为给定自旋时均值为 $\theta\sigma_i$。称两端粗叶与细胞质量正差按这个单位的有盖最优共同量为 $I_\theta$。由同稿 (2) 的证明，
$$
            L_\theta^2\le C_f(1+\theta g_k g_R/g_S)I_\theta
                            \le 2 C_f I_\theta.                    \tag{4}
$$
要支付的代价是从稍大的半径开始读树。

令 $1/2<a\le b<3/4$ 为滑动幂，选一次固定的
$$
              \frac{b-a}{3/2-b}<\lambda<1 .
$$
$g_S/g_k\ge cR^{-b}$ 且 $g_R\le C R^{-a}$，故 $\theta\ge cR^{-(b-a)}$。在粗站尺度 $r=R^\lambda$ 先用正的光滑概率核平滑，新增的独立噪声均方根至多
$$
        C u_R/(\theta r^{3/2})\le C' u_R g_r .
$$
从而初始相对界仍成立。终端的独立噪声直接积分后也只花 $O(R^{b-3/2})$，因为 $\theta g_R=\min(g_R,g_S/g_k)\ge cR^{-b}$。由[抽样起始稿 (10)](thinning.md)同一证明，得
$$
      L_\theta\le C_\delta\exp\left[-c_\delta
        \int_{R^\lambda}^R
             \mathbf1_{\{d(\mu_t,\mu_{kt})\ge\delta\}}\frac{dt}{t}\right].
                                                                    \tag{5}
$$
若固定 $k$，则 $\theta$ 有仅依赖 $k$ 的正下界，可从固定半径起步。此时 (5) 的积分下限可以改回一，常数允许依赖 $k$。

## 回到整场

取 $J=I^\circ$ 或 $J=L_\theta$，下列两项共同蕴涵 C。

* 固定 $k=2,3$ 时分别有 $\limsup_{R\to\infty}J(R,k)>0$。
* 有一列 $R\to\infty$ 满足 $\liminf_{k\to\infty}J(R,k)\ge R^{-o(1)}$。

第一项由整段历史抑制推出所有切线伸缩协变。对第二项反证时，若有两枚不同切线，则先固定 $R$，沿两列充分大的倍率 $k$，$\mu_{kt}$ 在 $1\le t\le R$ 各自接近两枚不同切线。只在 $R^\lambda\le t\le R$ 计数也有至少一列损失 $(1-\lambda)(\log R)/2$ 的长度，见[原格稿](mesh.md)。因此无需另证两条切线上的幂指数相同。两种实验都没有给出所需的跨格宽下界。
