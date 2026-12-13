# 极限两色图各有一枚无限簇且各自只有一端

ising-max-10，Lacia。采用[全部端图案 (1)–(3)](physical.md)（951cdeb0）、[一步接合 (1)](tunnel.md)（9c6fef6e）、[固定臂 (1)–(3)](arm.md)（8f41f29e）、[环带 (1)](ring.md)（821e1820）和 t16w [键镜秩一 (1)](../../20261211-conformal-locality/thermal-seam/nearest.md)（Git blob f3f54705）的候选前提。$\Pr$ 为未条件的原格折叠实键律，$\mu$ 为给定远连通后的单端极限图律。全篇不以 Comparator C 为前提。

## 局部事件

取颜色 $D$ 为 $S,T$ 中任一份。取 $r\ge1$，任意固定两站 $x,y$ 在半径 $r$ 盒内，$K$ 为同一盒内不含这两站的任意禁止通过的站集。半径 $l\ge4r$，记 $A_l$ 为下列局部事件，

* 根边 $e$ 两端异色且分别有本色实路到 $B_l$ 外壁。
* 在 $\Omega_l=B_l\setminus K$ 的正半格内，$x,y$ 各有 $D$ 色实路到 $B_l$ 外壁，但不沿 $\Omega_l$ 的实路相连。

则存在模型常数 $\gamma>0$ 使
$$
   \boxed{\qquad \frac{\Pr(A_l)}{b_l}+\mu(A_l)
                        \le C(r/l)^\gamma,\qquad b_l=p_l/l .\qquad} \tag{1}
$$
常数不依赖 $K,x,y$。因此 $\mu$ 下**每种颜色恰有一枚无限簇，删去任何有限站集后该色仍恰有一枚无限簇**。确实每个根簇都须无限，删有限集后由局部有限性仍有无限部分。若余图同色有两枚不同的无限簇，选其中两站，即对每个充分大 $l$ 都有 $A_l$。所有有限选择可数，故由 (1) 同时排除。

## 两种概率不能分别记账

写 $a_l=\Pr(A_l)/b_l,\ m_l=\mu(A_l)$。则
$$
               a_l\le C,\qquad m_l\le C a_l,\qquad
                    a_t\le C a_l\quad(t\ge l).                    \tag{2}
$$
首式由固定端双臂。第二式用 $F_l=h_e w_{A_l}$，其中 $w_{A_l}$ 为给原自旋的取键概率。热偶极系数 $L_{\rm b}(F_l)=m_l$，由全部端图案稿或直接与远端 $h_f$ 配对。因 $F_l$ 关于键镜奇且翻号偶，支撑半径 $l$，一次范数至多 $2 b_l a_l$，由热偶极上盖得第二式。第三式在固定倍径内用 $A_t\subset A_l$；相距更远时保留 $A_l$ 和半径 $C_0l$ 至 $t$ 的两色环带穿越，按相对混合与环带上盖即可。$m_l$ 自身非增。

还需处理如下可能，原格归一后的 $a_l$ 较大而 $\mu$ 上的 $m_l$ 很小。给定 $\delta>0$，取 $t\ge C_\delta l$。若
$$
              a_t\ge\delta a_l,\qquad
              a_{\lfloor t/32\rfloor}\le C_* a_l ,
$$
第二式中 $C_*$ 取 (2) 的常数即可，则
$$
                        m_l\ge c_\delta a_l .                      \tag{3}
$$
为证，$a_l>0$ 时有 $\Pr(A_t)\ge c_\delta'\Pr(A_{\lfloor t/32\rfloor})$，由固定倍径比较。按固定端双臂稿 (3) 的质量步骤，所有薄簇或窄条损失均可保留内侧的 $A_{\lfloor t/32\rfloor}$，因试验在 $t/2$ 附近。故取该稿两枚非负窗乘积 $P_t$（各乘 $t^{-3}$）有
$$
    c_\delta'' b_t a_l q_t \le E[F_l P_t].
$$
具体是给实簇独立赋号，$A_l$ 只读无号资料，所有项非负。在 $A_t$ 上两枚根簇各自有质量下盖的部分已足够。不把 $P_t$ 理解成指定路径的局部函数。又有 $E|P_t|\le C_\delta q_t$。由键镜秩一稿 (1)
$$
       E[F_l P_t]\le C_\delta b_t q_t
                     [m_l+(l/t)^{\gamma_0}a_l].
$$
取 $C_\delta$ 充分大使余项吸收，得 (3)。这一步只用原格热偶极定理，不要求对原格事件本身有先验的延续概率下盖。

## 归一后的严格幂损失

固定一步接合稿的倍率 $L$。对每个 $\lambda>0$，在 $l$ 充分大时
$$
             m_{Ll}\ge\lambda a_l
       \quad\Longrightarrow\quad m_l-m_{Ll}\ge c_\lambda a_l .    \tag{4}
$$
这是因为 $A_{Ll}$ 蕴涵 $A_l$ 且两根仍各自走到外壁。若 $A_l$ 后在 $\Omega_{Ll}$ 内接合，就已失去 $A_{Ll}$。用该稿 $R\to\infty$ 的版本即可，前件和后件都是固定范围内的事件。

现取足够大但固定的整数 $N$。反设 $a_{L^N l}>a_l/2$。由 (2)，每个 $a_{L^j l}$，$0\le j\le N$，均在 $[a_l/(2C),C a_l]$。固定小常数 $\delta=1/(2C)$，用 $t=L^N l$，对每个 $j\le N-n_0$，其中 $L^{n_0}\ge C_\delta$，(3) 得 $m_{L^j l}\ge c a_l$，$c>0$ 与 $N$ 无关。因此对 $0\le j<N-n_0$，(4) 给每步下降至少 $c' a_l$。取 $N$ 使 $(N-n_0)c'>C$，与 $m_l\le C a_l$ 矛盾。故 $a_{L^N l}\le a_l/2$。迭代、对余段用 (2) 并放大有界起点，得 (1)。

结论只涉及 $S,T$ 的两张实键图。它不声明电流分量本身只有一端，亦不从两枚无限簇推出磁化场律唯一。
