# 同时任意改写整张稀疏网格

这页允许看完记录才指定新类型，且网格上**全部站同时**改写。其余站不重抽。沿用[关键站](pivotal.md)第 1、4 节的题定模型、记号与候选。$d$ 条外腿固定，允许位置随 $R$ 改变。$\Gamma$ 预置在同样的分离体区内，最小站距 $s\ge1$，记 $N=|\Gamma|$。取
$$
           \gamma_*=\frac{3}{3+8\alpha}<\frac37 .
$$
若 $s\ge R^\gamma$，固定 $\gamma_*<\gamma<1$，有 $\rho>0$ 使
$$
 \boxed{\quad
 \mathbb P\{\exists I' : I'_{\Gamma^c}=I_{\Gamma^c},\
                    \mathcal L(m,I')\ne\mathcal L(m,I)\}
         \le C R^{-\rho} .
 \quad}                                                             \tag{1}
$$
多张预定网格可用并上界，每次在其中一张内改写。立方体规则网格可以有严格多于 $R^{12/7}$ 的站。这里不把重数改掉。网格各点可以很远，先前逐个控制关键站不能排除必须在两处或更多处同时改动才能改变的约束。

## 1　只用两个极端条件

固定 $m$。用 $+$ 表 $\Gamma$ 上所有 $J=+1$ 即全相等，用 $-$ 表全异或。令
$$
      D_\pm=E_{\nu_m}\prod_{u\in\Gamma}(1\pm J_u),\quad
      H_\pm=E_{\nu_m}\!\left[A_\lambda\prod_{u\in\Gamma}(1\pm J_u)\right],
      \qquad p_\pm=H_\pm/D_\pm.
$$
两种类型表都具有正概率。条件于两个极端的外部类型律按格条件分别随机小于、大于原边际。故
$$
 E_{\nu_m}\big[A_\lambda(I_{\Gamma^c},\mathbf1)
             -A_\lambda(I_{\Gamma^c},\mathbf0)\big]
                  \le p_--p_+ .
$$
左侧即固定外部后存在某种改写可改变该位的概率。由[关键站 (1)](pivotal.md)，在**每个** $m$ 下
$$
          |D_\pm-1|\le D_+-1=\sum_{\varnothing\ne D\subset\Gamma} j_D(m).
$$
于是 $|p_\pm-H_\pm|\le D_+-1$，对 $m$ 积分以后由同一式有
$$
   E_m(p_--p_+)
        \le E_m(H_--H_+)+2 E_m(D_+-1)\le 4\,\mathcal B,\quad
   \mathcal B=\sum_{\varnothing\ne D\subset\Gamma}
                 \frac{\langle S\mathcal J_D\rangle}{\langle S\rangle}.
                                                                 \tag{2}
$$
可在 $H_--H_+$ 整体积分后取绝对值。未对固定 $m$ 或带非齐次腿的 Fourier 系数擅取正号。整表至多 $4^d$ 项，故只须控制齐次量 $\mathcal B$。

## 2　任意阶的站权

对非空 $D\subset\Gamma$，令
$$
       l_u=\min(R,\min_{v\in D\setminus\{u\}}|u-v|),\qquad
       \frac{\langle S\mathcal J_D\rangle}{\langle S\rangle}
            \le C_d\prod_{u\in D} C\, l_u^{-4\alpha}.             \tag{3}
$$
为证明此式，在 $D$ 的每枚物理自旋周围取半宽 $c l_u$ 的小盒。所有盒有间隔且避开全部外腿，因为不同镜像之间有正比例的宏观距离。给定外部，各自旋条件均值至多 $C g_{l_u}$，用[临界一臂与单点预测][base]，小半径直接用一。没有外腿就可相乘。

有外腿时先固定它们的物理像。用如下成组选盒法免去 $\langle S\rangle$ 的小分母。把外腿按距离小于 $aR$ 连通成组，$a>0$ 足够小，只依赖 $d,c$。每组取各点半径 $aR/5$ 邻域的并，给外部条件。该组磁积预测的绝对值由全正边界上盖。下述证明只用正场的 GHS、FKG 和单点臂界。

**分离壳上盖。** 对至多 $d$ 枚标组成的任一组 $A$，各标到所给外部距离至少 $aR/6$，有
$$
 \left\|E(\sigma_A\mid\text{外部})\right\|_\infty
      \le C_{a,d}\sum_{\mathcal P}
          \prod_{ij\in\mathcal P} G(i,j)\,g_R^{\,|A|-2|\mathcal P|},
                                                                 \tag{4}
$$
$\mathcal P$ 跑不交部分匹配，$G$ 为原无限体积二点。在全正边界的鬼点图用通常单根消去直到全部实腿配完，若鬼点已被配走，原来仍是同一个零场扩展图。需要的只是全正二点上盖。由 GHS，非负场下的截断二点至多撤去场后的自由二点，后者至多 $G(i,j)$。两份均值各至多 $C_{a}g_R$，包括配鬼点的单腿。因此逐对有 $G(i,j)+C_a g_R^2$，展开即得 (4)。任意符号边界的绝对比较可直接用 FK。给所有边界点固定符号时，自由 FK 权乘边界簇颜色固定的因子，等同于全正边界的键律条件于相反号边界之间不连通。此事件递减。自旋积条件期望绝对值是每个不触边簇标数为偶的指示，该事件随开边递增，FKG 即给所用比较。重标可先消去。

在每组用 (4) 后，各项余下的未配腿总数为偶，两两配对补回，每对 $G\ge c g_R^2$。整张配对积至多原外腿矩，由 GKS。故各组上盖的乘积至多 $C_d$ 倍该矩。最后平均所有零色腿的物理像，得到 (3)。证明只需有界个外腿，$|D|$ 任意大时每多一站仍只付固定常数。

## 3　把邻点成对的代价求和

置 $p=4\alpha\in(2,3)$，令 $K_{uv}=C|u-v|^{-p}$，$u\ne v$，$K_{uu}=0$，$a=C R^{-p}$。常数取足。右边的乘积至多
$$
                 \prod_{u\in D}(a+\sum_{v\in D} K_{uv}).
$$
置 $\tau=\max_u\sum_v K_{uv}$。当 $\tau$ 充分小时，包含空集的乘积总和至多
$$
      \exp\{C(Na+\operatorname{Tr}K^2)\}.                           \tag{5}
$$
证明时展开为每站指向一个不同站或在原处取 $a$。每个连通分量或者是一株有一枚 $a$ 的树，或者是一圈带若干入树的图。固定根后，含 $j$ 条树边的入树总权至多 $4^j\tau^j$，因为可加平面次序，按平面树计数，按边逐次对孩子求和，放松标签不重复。故第一种总权至多 $2Na$，长度 $k\ge2$ 的圈总权至多 $2^k\operatorname{Tr}K^k$。由对称性，迹至多 $\tau^{k-2}\operatorname{Tr}K^2$。对所有分量作无序求和，放松不同分量间的不交要求，得 (5)。

网格堆积给
$$
 \tau\le C R^{3-p}s^{-3},\qquad
 Na\le C R^{3-p}s^{-3},\qquad
 \operatorname{Tr}K^2\le C R^3s^{-3-2p}.
$$
首两项只需 $\gamma>(3-p)/3$，最后一项要 $\gamma>3/(3+2p)$，后者更强，因为 $p>2$。在 (5) 中扣去空集，连用 (2)–(3) 得 (1)。可取
$$
       \rho=\min\{3\gamma+p-3,\ (3+2p)\gamma-3\}>0 .
$$

**物理版本。** 由 (2) 全部非空系数之和的控制，同一张 $\Gamma$ 上任意预定的四自旋奇偶图样 $\xi$，都有
$$
       2^N\Pr_{\rm spin}(\mathcal J|_\Gamma=\xi)=1+O(R^{-\rho}).
$$
条件于此图样后，任一分离的 $d$ 腿 $Z_\lambda$ 矩与原矩相差至多 $C R^{-\rho}\langle S\rangle$。用 $d=0$ 的展开处理分母。该物理条件化会改变重数和其余站的分布，(1) 中则把其它数据逐样本原封不动地保留。

[base]: ../../20261211-tangent-uniqueness/fk/screen.md
