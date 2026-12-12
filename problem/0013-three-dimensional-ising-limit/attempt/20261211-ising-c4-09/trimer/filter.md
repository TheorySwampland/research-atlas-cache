# 用同一份热谱窄带界反复消去旁带

Lacia，ising-max-09。候选。这里的额外输入为 04 [热谱窄带 (4)](../../20261211-scale-information/angle/peak.md)（ec5d144a），含 01 [热谱下盖 (3)](../../20261211-c4-01-dilation-order/polar/frequency.md)（82eb19d0）及该稿前提。适用于该稿小倍率接触，其他固定倍率需相应热谱输入。本文只用 (4) 对**所有**常系数微分多项式统一成立，不用 $\widehat h$ 非负。下文的 $o(1)$ 均沿所取子列，$O(s^{-\infty})$ 表示每个固定逆幂的上盖。

## 假设和目标

设 $0\ne h\in C_c^\infty(\mathbb R^3)$。令 $E$ 在每枚高二幂环 $[2^k,2^{k+1}]$ 中由至多 $J$ 枚中心 $c_{ki}$ 的 $2^{(1-c)k}$ 邻域与该环相交给出，$c>0$。对低频可取空集。假设对 $u=P(D)h$ 有
$$
 \int_{|\xi|\notin E}\langle\xi\rangle^{-\eta/2}
                   n_V(\xi)^2|\widehat u(\xi)|^2d\xi
 \le C\int\langle\xi\rangle^{-\eta}
                   n_V(\xi)^2|\widehat u(\xi)|^2d\xi ,              \tag{1}
$$
其中 $\eta>0$，同一组常数和同一个 $E$ 适用于任意复多项式 $P$。$n_V$ 正径向，$n_V(\xi)/n_V(\zeta)$ 至多为 $C\max(\langle\xi\rangle/\langle\zeta\rangle,\langle\zeta\rangle/\langle\xi\rangle)^C$，由所列热谱下盖、上盖、滑动幂及低频修改满足。假设
$$
               \liminf_{n\to\infty}
               n^{-2}\log\|\langle D\rangle^n h\|_2=0 .             \tag{2}
$$
将选出 $s\to\infty$、方向 $e$、常数 $d>0$ 和固定有限枚半径 $\rho_i=\rho_i(s)\to1$。对每个固定的任意大 $B$，有一枚微分窗的频率函数
$$
          f_B(v)=s^{3/2}\widehat{P_B(D)h}(sv),\qquad
          P_B(\xi)\text{ 可被 }|\xi|^{2N}\text{ 整除},
          \qquad N/\log s\to\infty ,
$$
其中 $P_B$ 随 $s$ 变化。令
$$
          G_s=\bigcup_i\{v:\ ||v|-\rho_i|\le s^{-d}\}.
$$
则对任意固定 $M<\infty$ 及 $e$ 的任意固定邻域 $U$，
$$
 \boxed{\quad
  \|f_B\|_2\le s^{o(1)},\qquad
  \|\mathbf1_{U\cap G_s}f_B\|_2\ge s^{-o(1)},\qquad
  \|\mathbf1_{G_s^c}(1+|v|)^M f_B\|_2\le C_{B,M}s^{-B}.
 \quad}                                                           \tag{3}
$$
允许依赖 $B$ 选一枚窗。半径、方向和 $d$ 不随 $B$ 变化。

## 量出对数频率的两侧尾

取 (2) 的整数列，写 $H(p)=\log\int |\xi|^p|\widehat h|^2d\xi$。有 $H'(n)\to\infty$，由 $H(2n)=o(n^2)$ 和凸性得 $H'(n)=o(n)$。取 $m\to\infty$ 使 $m H'(n)=o(n)$，可在 $[n/3,2n/3]$ 取 $p$ 满足
$$
      H'(p+t)-H'(p-t)\le t/m
                       \qquad(0<t\le n/5).
$$
确实违例中心的覆盖区间可取不交子族使三倍区间覆盖任一紧子集，原区间总长不超过 $2m(H'(n)-H'(n/10))=o(n)$。对紧子集先取有限覆盖再从长到短选择即可。

置 $s=e^{H'(p)}$，$K=\log s$，$K=o(n/m)$。取距 $p$ 不超过二的 $p_0\in4\mathbb N$，写
$$
   f(v)=s^{3/2}e^{-H(p_0)/2}|sv|^{p_0/2}\widehat h(sv),\qquad
                Y=|\log |v||,\qquad d\nu=|f(v)|^2\,dv .
$$
$\nu$ 是概率。分别积分 $H'(p_0\pm t)-H'(p)$ 得
$$
  \mathbb E_\nu e^{tY}\le 2\exp(C(t+2)^2/m)\quad(0\le t\le n/6).
$$
因而对任意固定 $\epsilon>0$，充分晚时
$$
       \nu(Y\ge y)\le C\exp[-c_1\min(m y^2,ny)]\quad(y\ge\epsilon).
 \tag{4}
$$
取 $t$ 为 $\min(my,n)$ 的小固定倍即可。取
$$
                  T=\max(2,\sqrt{K/\sqrt m}).
$$
则 $T^2=o(K)$、$mT^2/K\to\infty$、$nT/K\to\infty$。由 (4)，$Y>T$ 上即使乘 $\exp(C_0(1+T)(1+Y))$，积分仍为 $O(s^{-\infty})$，每个固定 $C_0$ 都可。$Y\le T$ 上这因子只是 $s^{o(1)}$。按 (4) 提取 $\nu$ 弱极限，它是单位球面上的概率，选支撑中任一 $e$。

## 每次消去都在同一组中心上

取与 $[se^{-T},se^T]$ 相交的全部二幂环，收集其中中心除以 $s$ 得表 $\mathcal R_s$，总数 $O(1+T)$，每个单位对数区间内至多 $J_1$ 枚。写
$$
 Q(v)=\prod_{\rho\in\mathcal R_s}
               \frac{|v|^2-\rho^2}{1+\rho^2}.
$$
它与任意子乘积的固定次幂都由前段所列指数因子上盖。特别在 $Y\le T$ 且 $s|v|\in E$ 时，至少一枚因子至多为 $s^{-c+o(1)}$，其余乘积为 $s^{o(1)}$。对固定整数 $l\ge0$，把 $Q^l f$ 用作 (1) 的微分窗。在 $Y\le T$，两边的权相对其在 $s$ 的值只差 $s^{o(1)}$ 的因子。在 $Y>T$ 的右边即使除去尺度中心权，费用仍是 $O_l(s^{-\infty})$。故
$$
  \|\mathbf1_{\{Y\le T,\ s|v|\notin E\}}Q^l f\|_2
              \le s^{-\eta/4+o(1)}\|Q^l f\|_2+O_l(s^{-\infty}).
$$
再乘一次 $Q$，区分环内两部分和 $Y>T$，归纳得某个与 $l$ 无关的 $\gamma>0$ 满足
$$
                   \|Q^l f\|_2\le C_l s^{-\gamma l}
                          \qquad(l\ge0\text{ 固定}).                \tag{5}
$$
可取 $\gamma<\min(c,\eta/4)$。这里的归纳对每个固定 $l$ 单独使用，未让次数和 $s$ 同时无约束地增加。

若 $Y\le T$ 且距所有半径超过 $s^{-d}$，则
$$
             |Q(v)|\ge s^{-C_1 d}\exp[-C_2(1+T)^2].
$$
这是因为与 $|v|$ 的对数距离不超过一的半径至多固定枚，其每枚因子至少 $s^{-d}e^{-C(1+T)}$，其他每枚至少 $e^{-C(1+T)}$。取 $0<d<\gamma/(2C_1)$，由 (5) 对任意固定 $l$ 成立，在这些窄管外 $f$ 的二次范数为 $O(s^{-\infty})$。同样可乘任意子乘积固定次幂和 $(1+|v|)^M$。

## 留下单位球附近的有限枚半径

对与一的对数距离不超过一的有限表取子列，使长度固定且各项收敛。保留其中趋于一的半径，其余全部（包括表外更远者）构成乘积 $Q_{\rm out}$。保留表非空，否则与 $\nu$ 极限矛盾。取 $f_B=Q_{\rm out}^{l_B} f$。靠近任一未保留半径的 $s^{-d}$ 窄管时，$Y\le T$ 内 $|Q_{\rm out}|\le s^{-d+o(1)}$。取 $l_B>(B+1)/d$，连同 (5) 后的外部上盖和 (4) 得 (3) 最后一项。

在单位球面足够小的固定邻域中，所有被消去的半径都有固定对数间隔，$|Q_{\rm out}|\ge\exp[-C(1+T)^2]=s^{-o(1)}$。因 $e$ 属于原概率极限的支撑，在任意小固定邻域内用原下盖，结合刚证的上盖得 (3) 第二项。第一项由 (4) 后的权估计自动成立。可整除次数 $N=p_0/4$ 未减少，且 $N/K\to\infty$，完成证明。
