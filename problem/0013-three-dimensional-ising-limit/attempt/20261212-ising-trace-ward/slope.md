# 原格磁斜率与球外正和的差只付迹的大小

Lacia，`ising-trace`。承接[零场单磁伸缩荷 (1)–(8)](flux.md)，另用[横面比较 (1)](area.md)、[一侧检出 (3)](test.md)、[多磁标 (7)](background.md)及其各项候选输入。本页首个上盖不需要固定点选择。

## 结果

用 $q_N=G(0,N e_1)$，$g_N=\sqrt{q_N}$，$N$ 为正整数。以 $D=P_3-(P_1+P_2)/2$ 记最近邻键差，
$$
     s_j=2^{2j}\sqrt{\sum_{y\in\mathbb Z^2}E[D(0)D(y,2^j)]},\qquad
     \Delta_N=-\frac N{4q_N}(q_{N+1}-q_{N-1}).
$$
对某个固定 $\rho>0$ 和所有 $N\le t\le2N$、$j=\lfloor\log_2 N\rfloor$，有
$$
 \boxed{\quad
      |\Delta_N-d(t)|+|d(t)-d(N)|
          \le C\left(2^{-\rho j}
                    +\sum_{k\ge j_0}2^{-\rho|j-k|}s_k\right).
 \quad}                                                             \tag{1}
$$
其中 $d$ 的定义只用真实零场固定键差与单磁荷。单用正的应力两点上盖，右侧只知有界。若已取得迹的平方根在二幂上可和，就有更具体的收敛
$$
 \boxed{\quad
       \log g_N+\sum_{0<|x|\le N} A(x)
               \longrightarrow c_0\in\mathbb R
       \quad\text{若 }\sum_j s_j<\infty .
 \quad}                                                             \tag{2}
$$
这里的条件本身足以推出完整 C。用 07 等较强候选还可由 C 得此条件，参见[横面稿 (2) 后](area.md)。于是已有 C 时，纯幂振幅也等价于球内有号和
$$
        \lim_{N\to\infty}
          \sum_{0<|x|\le N}\left(A(x)
                       -\frac{\Delta_\sigma}{4\pi |x|^3}\right)
                         \quad\text{为有限实数}.                    \tag{3}
$$
(3) 不要求绝对可和。只知道 $|x|^3 A(x)\to\Delta_\sigma/(4\pi)$ 不够。

## 真正迹的外预测

用 $h_j(\rho)$ 表 (1) 右边括号。可取 $\rho>0$ 充分小，使
$$
        r^3\|Q_r S\|_\infty\le C h_j(\rho)
                      \quad(r\asymp 2^j).                          \tag{4}
$$
说明从[外壳 (6)](shell.md)传递的一步。对 $r=2^j$，用 $S^{[m]}$ 截到半径小于 $r/8$ 的固定比例壳，误差 $O(r^{-3-\tau})$。按[一侧检出 (3) 的证明](test.md)，用三次权及任意小 $\delta_1>0$ 得
$$
    N_j\le C_{\delta_1}\big(c_j+2^{-\tau' j}\big)
                                      +2^6\delta_1 N_{j-2},
  \qquad N_j=2^{3j}\|Q_{2^j}S\|_2 .
$$
这里 $c_j=2^{3j}\sqrt{C_{\rm tr}(2^j,0)}$，取整面高度 $r/2$，$\tau'$ 可减半。每次用本次的 $S^{[m]}$，误差已在该次支付；递推对象仍是**同一** $S$。按[横面 (1)](area.md)比较 $c_j,s_j$，先选小的 $\delta_1$ 再减小 $\rho$，几何求和给二次上盖。再留一层缓冲和同一截断，用相对密度上盖从内邻接面转到外图样上确界，得 (4)。

选小 $\delta>0$，$\ell=2^m\asymp N^{1-\delta}$，$u=N^{1-\eta}$、$0<\eta<\delta/2$，$L=N^\xi$，$\xi>0$ 充分小。下文所有迹用共同 $m$，可使
$$
 r^3\|Q_{cr}\Theta^{[m]}\|_\infty\le C h_k(\rho)
    \quad(u/10\le r\le C LN,\quad r\asymp 2^k)                     \tag{5}
$$
对所需的各个固定 $c>0$ 成立。由 (4) 和 $r^3\ell^{-3-\tau}$ 有严格余幂即可。$V$ 的外投影恒零。相应的 $B$ 只用常数上盖。若 $x$ 与原点距离为 $r$，同时把原点磁点用半径 $cr$ 的壳代表，故
$$
   |\mathscr L(\Theta^{[m]}(x)\sigma_0)|\le C r^{-3}h_k(\rho).
$$
由[硬球荷 (2)](flux.md)两次使用同一 $m$，立即给 (1) 第二项。

## 对两枚磁点作中间尺度的伸缩

记 $p=Ne_1$，$P=\{0,p\}$，设
$$
       J(x)=q_N^{-1}E[\Theta^{[m]}(x)\sigma_0\sigma_p].
$$
先得
$$
             \sum_{|x|\le LN} J(x)
                   =-2\Delta_N+O(N^{-\epsilon}) .                  \tag{6}
$$
取物理速度 $x$ 乘以在 $LN$ 内为一、$2LN$ 外为零的光滑径向截断，式中 $x$ 是格点单位。中心固定倍 $N$ 用[多磁标 (7)](background.md)，右侧为 $N E[\sigma_0\delta_1\sigma_p]/q_N$，其中 $\delta_1$ 是第一轴中心差分。余下速度按二幂壳 $r\gtrsim N$ 分片，在每个小片用[磁标 (2)](pin.md)的无标式。两磁点先各取半径 $c N$ 的壳代表，上确界乘积 $\le Cq_N$。每片速度除以 $r$ 后有固定光滑上盖，所有误差的和为
$$
           O\left(N^{-\epsilon_0}
                   +\sum_{N\lesssim r\lesssim LN}
                        (r^{-\tau}+r^3\ell^{-3-\tau})\right)
                              =O(N^{-\epsilon_1})
$$
以二幂求和，先取 $\delta,\xi$ 充分小。截断带本身只须另付 $O(L^{-\alpha})$，因为中心化应力在半径 $cLN$ 的壳上为 $O((LN)^{-3})$，与两磁点组之间用[有号混合 (1)][rank]的密度误差即可。这里 $\alpha>0$ 是滑动下幂。得 (6)。

取固定光滑 $\chi$，半径一内为一、二外为零、非增。以 $\psi(t)=\chi(t)+t\chi'(t)/3$，$w(t)=-t\chi'(t)$。对每个 $a\in P$，
$$
       \sum_x\psi(|x-a|/u)
          \left[J(x)-\mathscr L(\Theta^{[m]}(x-a)\sigma_0)\right]
                                   =O(N^{-\epsilon_2}) .            \tag{7}
$$
在格点用物理速度 $(x-a)\chi(|x-a|/u)$。在双磁端配对中，应用[磁标 (1)](pin.md)，中心速度为零；另一磁点先换其半径 $cN$ 的代表。除以 $q_N$ 后误差上盖 $C u^{-\epsilon_0}g_u/g_N$，此处磁标余幂需留意。详述参数如下。

对该次应用，把内盒半径取 $d\asymp\ell$，速度母尺度为 $u$。取 $\eta$ 充分小使 $\gamma\eta$ 小于磁标稿在 $\ell\asymp u^{1-\delta'}$、$\delta'\in[\delta/2,2\delta]$ 的共同余幂乘 $(1-\eta)$。这批指数在正紧段有共同下界，只须一开始把 $2\delta$ 选在许可范围内。对单磁荷版本用[式 (4)](flux.md)，没有损失。两份 Ward 公式把迹换成同一 $w$ 权的剪切，只在 $|x-a|\asymp u$。此处剪切和中心磁点各用分离壳，内端乘积范数至多 $C u^{-3}g_u$。按[有号投影 (2)][rank]，另一点用 $c N$ 壳，替换为无穷远磁荷时每站费用 $\le C u^{-3}(u/N)^\zeta$，求和有严格幂。于是 (7) 成立。这样无需在带接触的内球逐格套远磁荷近似。

## 局部差可求和

对 $a\in P$ 和 $2u\le |x-a|=r\le N/8$，同一有号投影给
$$
       |J(x)-\mathscr L(\Theta^{[m]}(x-a)\sigma_0)|
                    \le C r^{-3}h_k(\rho)(r/N)^\zeta .             \tag{8}
$$
在 $u\le r\le2u$ 同样适用。内端取 (5) 的壳及中心磁壳，费用 $C r^{-3}h_k(\rho) g_r$，外端 $C g_N$，投影再给 $g_N/g_r$ 和余幂，除以 $q_N$ 正好。若距离比只为固定倍，可分离三处取壳后直接上盖，调整常数。以权 $1-\psi(r/u)$ 在半径 $N/8$ 内应用 (8)，加上 (7)，就把每个端点的内球换成同一磁荷的硬球和。

其余与两点相距至少 $N/8$ 的部分，距原点 $O(N)$ 时由三个互离壳给 $C h_j(\rho)$ 的总费用；更远 $r\gg N$ 的壳用 (5) 和[有号混合 (1)][rank]，每层总费用为 $C h_k(\rho)(N/r)^\alpha$。再将两份硬球磁荷各自补到半径 $N$，按 (5) 只付固定层的 $C h_j(\rho)$。由 (6)、(8) 和[球外公式 (2)](flux.md)可知
$$
      |\Delta_N-d(N)|
              \le C N^{-\epsilon}
                   +C\sum_k 2^{-\min(\zeta,\alpha)|j-k|}h_k(\rho).
$$
将 $\rho$ 缩小到严格小于各出现的指数，得 (1)。

## 求和常数

由格轴正传递和固定倍率比较，$|q_{N+1}-q_N|\le C q_N/N$，二阶差 $O(q_N/N^2)$。故
$$
     \log(g_{N+1}/g_N)=-\Delta_N/N+O(N^{-2}).
$$
若 $\sum s_j<\infty$，(1) 使 $\log g_N+\int_1^N d(t)\,dt/t$ 有有限极限，因 $d$ 有界且每个二幂段只付 $C h_j$。又 $\sum_j |d(2^{j+1})-d(2^j)|<\infty$，同一式给全距 $d(N)$ 收敛。对[正和 (1)](flux.md)换序，
$$
         \int_1^N d(t)\frac{dt}{t}
            =\sum_{0<|x|\le N} A(x)
                      +\frac{d(N)}3-\sum_{x\ne0}|x|^{-3}A(x).
$$
末项有限，得到 (2)。有 C 时 $d(N)\to\Delta_\sigma$，例如用 (1) 和 $q_{\lfloor sN\rfloor}/q_N\to s^{-2\Delta_\sigma}$，对数积分一档即可。最后 $\sum_{0<|x|\le N}(4\pi|x|^3)^{-1}-\log N$ 有有限极限，逐格胞与径向积分比较，梯度误差的远尾绝对可和。故得 (3)。

[rank]: ../20261211-tangent-uniqueness/higher/signed.md
