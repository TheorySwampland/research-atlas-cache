# 中心增量可否越根，等价于去核后的孔心磁化有无损失

Lacia，ising-max-09。候选。接[首个原质量尺度 (1)–(3)](origin.md)（cac01ba2）、[变分 (1)–(2)](variation.md)（22b592ae）、[补偿 (1)–(4)](toll.md)及 04 [盒内代换 (1)–(4)](../../20261211-scale-information/contact/coarse.md)（f8e935fc）。另用[双壁 (2)](bridge.md)、[外区 (3)、(5)](basin.md)（89116029）和 01 [强源保留段](../../20261211-c4-01-dilation-order/walk/boundary.md)（8c96905c）。

## 选取口径

沿用首个原质量尺度稿的两场 $Z,W$ 及同一正测度 $m$。对 $U=Z,W$，各以 $f_n$ 记所在场 $U_n$ 的归一极值 $z_n,w_n$，$F_{U_n}(f_n)=1$。选非空紧支补偿方向 $0\le b\le m$，可取变分稿允许的整格并或边界零质量小盒上的限制。固定地换一次共同长度和磁单位，使 $b$ 支于充分小的 $Q_\gamma(o)$，$\gamma$ 如曲线 (1)，$g_U(1)\asymp1$。原格上相应两份 $b_n\le f_n$ 相差同一比例 $\rho_n$。

$F_{U_n}(f_n|_{Q_2})$ 有统一余量，$q_o(f_n|_{Q_1^c})\le C$ 由外区 (5)。按双壁选面，取固定 $r\in[5/4,7/4]$，使 $m(\partial Q_r)=0$ 且沿同一子列两张表
$$
                  h_n=f_n|_{Q_r},\qquad k_n=f_n-h_n
$$
都满足磁荷分式 (1)。每行可使共同好集占至少一半长度，取其上极限。写 $h=m|_{Q_r},\ k=m-h,\ m_D=m|_{Q_D},\ k_D=m_D-h$，$D>2$ 只取零边界半径。再取共同子列使
$$
 \begin{aligned}
    q_o^{U_n}(k_n)&\to Q_U^*,\qquad C(h_n,k_n;b_n)\to C_U\asymp1,\\
    q_o^{U_n}(k_n|_{Q_D})&\to Q_{U,D}=q_o^U(k_D)
                            \uparrow Q_U\le Q_U^* .
 \end{aligned}                                                      \tag{1}
$$
最后一行在每个固定 $D$ 用代换 (2) 及原质量无修正，孔心离源有正距。$Q_U$ 按这些截断定义。

## 可否在中心再加一点

记
$$
   \theta_{U,D}=\sup\{s\ge0:F_U(m_D+s b)\le1\},\qquad
         F_U(m+s b)=\sup_{D>2}F_U(m_D+s b).
$$
有
$$
 \boxed{\quad Q_U^*=Q_U
          \quad\Longleftrightarrow\quad\theta_{U,D}\downarrow0
          \quad\Longleftrightarrow\quad
           F_U(m+s b)>1\ \text{对一切 }s>0 .
       \quad}                                                       \tag{2}
$$
且在这个情形下
$$
       \boxed{\quad\theta_{U,D}=(C_U+o(1))(Q_U-Q_{U,D}).
              \quad}                                               \tag{3}
$$
特别小侧 $Z$ 若满足 (2)，大侧 $W$ 也满足，由首根序直接给出。此时 $\theta_{Z,D}\ge\theta_{W,D}$ 给两种磁化尾差乘各自的常数后的渐近序。

## 有限截断的根位置

固定 $D$，$0\le s\le s_0$，$s_0>0$ 充分小且不依赖 $D$。若 $F_{U_n}(f_n|_{Q_D}+s b_n)$ 的某个子列极限 $\lambda\ge1$，则它恰为 $F_U(m_D+s b)$。确实固定阶单腿系数按变分稿最后一节传递。原列在某个固定小半宽上有统一首根余量，取小 $s_0$ 后改表也有。因此若 $\lambda\ge1$，强源保留段使首磁谱质量有固定正下盖，常数可读 $D$。先传固定阶再用半径公式，得 $F_U(m_D+s b)\ge\lambda$。相反方向只须在每个 $2j+1$ 阶用上盖 $(1+s_0)f_n(Q_D)\lambda_n^{2j}$，$\lambda_n$ 为改表首倒根。这个方向对任何子列极限成立。由凸性及 $F_U(m_D)<1$，第一处等于一以后严格增加。故原格根位置
$$
    \theta_{U,D,n}=\sup\{s\ge0:F_{U_n}(f_n|_{Q_D}+s b_n)\le1\}
$$
与 $\theta_{U,D}$ 都截到 $s_0$ 后，前者收敛到后者。

若 $Q_U^*=Q_U$，从 $k_n$ 减到 $k_n|_{Q_D}$，补偿稿中的 $E$ 递次趋零。由该稿 (1) 有
$$
       \theta_{U,D,n}=(C(h_n,k_n;b_n)+o(1))
           [q_o^{U_n}(k_n)-q_o^{U_n}(k_n|_{Q_D})].
$$
每个固定 $D$ 先取 $n$ 充分大，再送 $D\to\infty$，配合截顶收敛得 (3)。若 $Q_U^*>Q_U$，沿同一删量线段先只使孔心磁化下降小固定量 $\epsilon$，由连续性可行。补偿稿 (2) 与系数两面界给所需正补偿至少 $c\epsilon$，取 $\epsilon$ 小使路径可延拓。删完只会增加所需正量。故所有充分大的 $D$ 都有 $\theta_{U,D}\ge\min(s_0,c\epsilon)>0$。这证明 (2)。

固定孔改选允许的非空中央方向时，(2) 第一项不变。因总质量无穷，真空二点下盖给 $Q_U-Q_{U,D}>0$。故在 (2) 成立时，(3) 还给固定 $h,b$ 下 $C_U$ 的极限唯一性。
