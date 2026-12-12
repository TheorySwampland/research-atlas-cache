# 有界离散伸缩响应的充分条件

沿用[三路分支 (1)–(4)](branch.md)、[原格的四系数 (1)–(5)](lattice.md)及全部候选前提。这里不需要每枚切线的短距聚点再次包含它自身。用 $Q_R$ 表面上半宽 $R$ 的格方片。对局部实表读数 $F$，令
$$
       u(F)=E\sum_x F_x(D),\qquad
       \mathcal B_R(F)=\ell_\sigma E_\tau
           \sum_{x\in Q_R,\ i=1,2}
               x_i\,\frac{S_{x+e_i}-S_{x-e_i}}{2}\,F_x(D)
$$
其中 $\sigma,\tau$ 为同一原格自由态的独立样本，$S=\sigma+\tau,D=\sigma-\tau$，$\ell_\sigma$ 是第一层磁荷。只要 $F$ 读 $Q_R$，$\mathcal B_R(F)=b(F)$ 就不随半径上限改变。$p(F),d(F)$ 也见原稿 (2)。

## 原格结论

若有一条实际磁切线不满足尺度律，则存在固定 $c,C>0$，对每个充分大整数 $n$，有任意大的整数 $R$ 及只读 $Q_R$ 的光滑奇函数 $F$，关于格正方形群不变，满足
$$
 \boxed{\begin{aligned}
     &0\le F_x(d)\le R^{-2}\qquad
                           (\text{所有实表 }d,\ x\in Q_R),\\
     &p(F)+d(F)+u(F)\le C e^{-cn},\\
     &\mathcal B_R(F)\ge c n .
 \end{aligned}}                                                     \tag{1}
$$
每一项 $p,d,u$ 皆非负。这里的函数可以另要求，在预先固定任意阶数 $m\ge2$ 及任意 $\delta>0$ 后满足
$$
 \begin{split}
      R^2\sup_{x,i,d}|F_{x+e_i}(d)-F_x(d)| &\le\delta,\\
      R^2\sup_{x_1,\ldots,x_k,d}
           |\partial_{x_1}\cdots\partial_{x_k}F(d)|
                                          &\le\delta\quad(2\le k\le m).
 \end{split}                                                        \tag{2}
$$
$x\notin Q_R$ 时偏导为零。以上可取 $m=n,\ \delta=e^{-n}$，$c,C$ 不变。并未给 $R$ 相对 $n$ 的上界。

所以，假如在某个固定 $m,\delta$ 下，对按后文 (5) 由同一组三路函数反复生成、保留任意词集、乘同一正常数且满足 (1) 第一行与 (2) 的 $F$，即使仅在 $p(F)+d(F)+u(F)\le\delta$ 时，有
$$
                  \sup_{R,F}\mathcal B_R(F)<\infty ,             \tag{3}
$$
就能证明每条实际切线有尺度律。上界可以依赖三路函数，不依赖深度和各层半径。再依赖 07 端[慢漂移的候选链](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)即得 C。此处不主张 C 反过来蕴涵这个原格上界，也没有证明 (3)。早先容许全部光滑函数的 (3) 已失效，见[格站反例](alias.md)。这项修正不改变 (1)–(2) 的构造。

## 识别位置时只保留中间半段

取无尺度律切线 $U$，按[三路分支 (2)](branch.md)取光滑三路 $V_i$ 并用格正方形群平均。群平均不改变 $p_i,d_i,b_i$，(2) 的包络也一起平均。另记
$$
           u_i=E\int \nabla_z V_i(D_U)\,d^2z .
$$
$p,d,u$ 都是严格正的概率向量。以下在词上以
$$
       B_n=\sum_{j=1}^n d^{\otimes(j-1)}\otimes b\otimes p^{\otimes(n-j)}
$$
作同一有号表。可选词集 $A_n$ 同时满足
$$
 \begin{aligned}
        B_n(A_n)&\ge c n,\\
        p^{\otimes n}(A_n)+d^{\otimes n}(A_n)+u^{\otimes n}(A_n)
                                       &\le C e^{-cn}.             \tag{4}
 \end{aligned}
$$
事实上只在中间半段 $[n/4,3n/4]$ 放[辨认稿](branch.md#一个有限字母表)中的稀疏候选点，照旧不用候选点上的字母定位。再要求最初和末尾各 $\lfloor n/5\rfloor$ 个字母中某个指定字母的经验频率，分别离 $d_i,p_i$ 至多 $|d_i-p_i|/4$，其中指定 $i$ 满足 $d_i\ne p_i$。称此事件为 $E_n$。当真切换在任一候选点时，按独立有界变量的指数尾界，该事件失败的概率指数小。任何同一概率向量的乘积律在两个区间中至少一个要偏离自身期望至少 $|d_i-p_i|/4$，所以 $E_n$ 的概率也指数小。将原检验 $T$ 乘 $\mathbf1_{E_n}$，由于未读取任何候选字母，位置辨认的全部零均值消去精确保留。故 $B_n(T\mathbf1_{E_n})\ge c n$。

需注意 $B_n(E_n)$ 未必为零。为获得正部的线性下盖，可将 $T\mathbf1_{E_n}$ 与 $\mathbf1_{E_n}$ 同时考虑。直接计算 $B_n(E_n)$，标记若在两端样本区间外，未被读取，因 $\sum b_i=0$ 而贡献零。若标记在任一端的样本区间内，另一端区间正好服从其目标分布，但本区间可能在切换附近。为免支付这些项，改用如下非负权。
$$
                 \Phi(\omega)=\mathbf 1_{E_n}(\omega)
                       \frac{1+r_{\omega_{\hat j}}}2 .
$$
若 $|B_n(E_n)|=o(n)$ 即有 $B_n(\Phi)\ge c'n$。该小量可统一证明。对每个位于首段的标记，固定其它远段取值，消去 $\sum b_i$ 后所付至多 $C$ 倍“余下首段指定字母出现次数距离阈值不超过一”的概率。余下次数为若干独立 Bernoulli 变量之和，参数分别是 $p_i$ 或 $d_i$。其中至少一类有 $\gtrsim n$ 项，其二项分布最大单点概率为 $O(n^{-1/2})$，可由 Stirling 或相邻项比直接得出。加上另一类独立计数不增加最大单点概率。末段同理。故 $|B_n(E_n)|\le C\sqrt n$。取 $E_n$ 内有号表的正部支撑即可得 (4)。

## 在同一原格从内向外复合

取趋于 $U$ 的整数半径列。初始空词输出 $F_\varnothing(d)=d_0$，有 $(p,d,b,j,u)=(1,1,0,1,1)$。固定当前所有词 $\omega$ 的有限支撑读数 $F_\omega$。对它们选取同一个任意大的新半径 $L$，沿上述列，追加外层 $i$，
$$
 \begin{split}
     U_{\omega,l}(d)&=\frac1{L^2}
            \sum_x f_l(x/L)
                        \frac{\tau_x F_\omega(d)}{p(F_\omega)c_L},\\
     F_{\omega i}(d)&=p(F_\omega)c_L
                       \Psi_i(U_{\omega,1},\ldots,U_{\omega,m_0}).
 \end{split}                                                       \tag{5}
$$
这里 $V_i=\Psi_i(D(f_l):l\le m_0)$，将三路的全部窗并为固定的有限表。新输出为奇且对格正方形群不变。按[原格四系数 (3)](lattice.md)，各词五系数可任意逼近
$$
 \begin{split}
   (p_{\omega i},d_{\omega i},b_{\omega i},j_{\omega i},u_{\omega i})
     =\big(p_\omega p_i,\ d_\omega d_i,\
                  b_\omega d_i+j_\omega b_i,\ j_\omega p_i,\ u_\omega u_i\big).
 \end{split}                                                       \tag{6}
$$
其中 $u$ 的公式以 $A=\sum_x(F_\omega)_x(D)$ 代替[原格稿](lattice.md)的 $C(F_\omega)$。$A$ 是固定有界局部函数，它按面窗的普通格平均在二次空间趋于均值乘窗质量，由相对混合直接求和。对其余因子 $\Psi_{i,l}$ 先换入同稿的 $u^0$ 再用真面收敛即得。每一步的理想 $p$ 都严格正，故可保持实际 $p$ 也严格正。对于任意固定 $n$，所有层的误差可选得使 $n$ 步后五个表的总绝对误差小于 $e^{-n}$。这里只是有限次选取，不需要统一的逼近速度。

如把词按从最外层到最内层记录，则 $n$ 步后的理想表依次为 $p^{\otimes n},d^{\otimes n},B_n,p^{\otimes n},u^{\otimes n}$，见 (6) 从 $j_\varnothing=1$ 归纳。这里 $j$ 在原格上不假定与 $p$ 完全相同。对称性及 $\mathcal D_i^{\rm lat}$ 的传递使两列极限系数相同，这正是保留第四个系数的作用。

每一词递增，且所有输出的总和是线性函数。确实先在 (5) 对 $i$ 求和，得
$$
         \sum_i F_{\omega i}
                   =\frac1{L^2}\sum_x f(x/L)\tau_x F_\omega .
$$
因 $f$ 以面面积积分为一，格质量 $L^{-2}\sum_x f(x/L)$ 趋一。每层可同除该格质量，不改变 (6) 极限。故总输出为 $D$ 的一个格概率平均。最外半径为 $L$ 时取 $R=\lceil K L\rceil$，$K$ 为仅依赖所取窗的固定常数，覆盖前面所有固定支撑及本层支撑。令 $L$ 足够大，之前的总支撑半径可小于 $L$。总输出的梯度逐站不超过 $C_f L^{-2}$，正是最后一次与格概率的卷积上盖。保留 (4) 的词再求和，同乘固定小正数，即得 (1) 三行。此常数只取决于 $K,f$，与 $n$ 无关。

## 所有固定阶的离散光滑性

对实表函数 $H$ 置
$$
 \begin{aligned}
   A_k(H)&=\sup_{v_2,\ldots,v_k}
       \sum_x\big\|\partial_x\partial_{x+v_2}\cdots
                        \partial_{x+v_k}H\big\|_\infty,\\
   A_*(H)&=\max_{i=1,2}
       \sum_x\big\|H_{x+e_i}-H_x\big\|_\infty .
 \end{aligned}
$$
上确界取全实表。$k=1$ 时无相对位移。$A_1\le1$ 对单词成立，因它的梯度逐点被总概率窗上盖。对 (5) 的第 $k$ 阶偏导，若微分全落到同一输入槽的同一份 $F_\omega$，其对 $A_k$ 的贡献至多 $C A_k(F_\omega)$，对 $L^2$ 倍的逐坐标偏导上界也至多 $C A_k(F_\omega)$。这里 $L^2$ 是半径平方。前一估计用外窗绝对值的格总和，后一估计用格上确界和原读数相对位移求和。常数对三路、全部半径、全部原读数统一。

若落到 $j\ge2$ 个输入因子，对 $L^2$ 倍的逐坐标偏导费用为
$$
             C_k(p(F_\omega)c_L L^2)^{1-j}
                             \prod_{a=1}^j A_{k_a}(F_\omega),
                  \qquad \sum_a k_a=k .
$$
这是对每个卷积因子单独按相对位移求和。原读数固定时上式趋零，因为 $c_L L^2\to\infty$。对 $A_k$ 的费用同样趋零，因求和通过的站数至多 $C L^2$。对 $A_*$ 直接用一阶公式，空间差分只打在 $F_\omega$ 的两个偏导上，得 $C A_*(F_\omega)$，$L^2$ 倍的逐坐标上界亦同。第一步 $F_\varnothing$ 线性，$k\ge2$ 没有单槽传播项。第一步一阶偏导的空间差分则由 $f_l$ 的光滑性得 $A_*=O(1/L)$。

固定 $n,m,\delta$，各步先取上述趋零项足够小，吸收随后有限次的常数传播和至多 $3^n$ 项求和，且与 (6) 的精度同时达到。便有 (2)。此结论未把原格的一阶中心差分替换成任意光滑插值的空间导数。
