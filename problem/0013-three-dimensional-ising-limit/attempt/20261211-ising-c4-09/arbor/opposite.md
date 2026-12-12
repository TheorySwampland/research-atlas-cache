# 两枚首根前角表的反向配分比随铁磁键增加

Lacia，ising-max-09。候选。接本端[差窗无零域 (1)](../cosine/difference.md)、[余弦锥 (1)–(2)](../cosine/cone.md)（6ef8c89c），[全角 Rayleigh (7)](../coefficient/minimum.md)、[三站传递 (5)](../deform/transfer.md)（f7149bd0），t13t [删图序 (2)–(3)](../../20261211-conformal-locality/choice/magnetic/delete.md)（e0a8b8ce），05 [实标展开 (3)](../../20261211-ising-c4-05/zero/modulus.md)（695786a6）。下文 $K$ 对两张表对称，不是两表同时同号加在一起时的配分。

## 键序

有限零场二体铁磁图 $G$，配分 $Z_G$ 以本图零场归一，$M_G(u)=Z_G(i u)$。$u,b\ge0$ 各自严格在首根前，支撑可重叠。令
$$
               K_G(u,b)=\frac{M_G(u-b)}{M_G(u)M_G(b)} .
$$
若 $D\le G$ 逐键删弱或删站且丢弃相应角，$0\le v\le u,\ 0\le c\le b$，则
$$
           \boxed{\qquad 1\le K_D(v,c)\le K_G(u,b).\qquad}         \tag{1}
$$
更明确地，对任何边 $ij$，写
$$
    H_{ij}(w)=G_{ij}-E_{i w}[\sigma_i\sigma_j],\qquad
    q_j(w)=-\partial_{w_j}\log M_G(w).
$$
这里 $G_{ij}$ 是当前图的零场二点。则
$$
 \begin{aligned}
      H_{ij}(u-b)&\le
        \begin{cases}
            H_{ij}(u)&q_j(u-b)>0,\\
            0&q_j(u-b)=0,\\
            H_{ij}(b)&q_j(u-b)<0 ,
        \end{cases}\\
  \partial_{J_{ij}}\log K_G(u,b)
       &=H_{ij}(u)+H_{ij}(b)-H_{ij}(u-b)
                               \ge\min\{H_{ij}(u),H_{ij}(b)\}.
 \end{aligned}                                                     \tag{2}
$$
任一端都可作 $j$，故异号时还可用两种方向。第二行的两个非负量都在单独首根前计算。允许原来没有该键的单侧导数。

### 只沿分母有固定符号的线段移动

由差窗无零域，从 $-b$ 到 $u-b$ 再到 $u$ 的各段及所用矩形均有 $M_G>0$。对实角的全角 Rayleigh 给 $\partial_{w_l}q_j\ge G_{jl}\ge0$，所以
$$
          \partial_{u_j}\log K_G=q_j(u)-q_j(u-b)\ge0,\qquad
          \partial_{b_j}\log K_G=q_j(b)+q_j(u-b)\ge0 .
$$
这也给常数一下盖。若 $q_j(u-b)>0$，沿 $w=u-t b$ 从 $t=1$ 到零，$q_j(w)$ 保持正且非减。在整个段上
$$
            U_{ij}(w)=\frac{H_{ij}(w)}{q_j(w)}
              =q_i(w-\tfrac\pi2 e_j)-G_{ij}q_j(w-\tfrac\pi2e_j)
$$
有定义且逐角非减，由三站传递 (5)。若起始 $U_{ij}$ 非正，则 $H_{ij}(u-b)\le0$。否则两个正因子各不下降，故 $H_{ij}(u-b)\le H_{ij}(u)$。若 $q_j(u-b)<0$，整体翻号，改从 $b-u$ 补到 $b$。若等于零，$H_{ij}(w)=q_i(w)q_j(w)+G_{ij}-\Gamma_{ij}(i w)\le0$，仍用全角 Rayleigh。由此得到 (2)，不曾带着 $U$ 穿过它的分母零点。

由删图序，增键从 $D$ 到 $G$ 时两张正表仍各在首根前。沿路径积 (2) 即得键比较。删站可先在小图中补零场孤站，待加回角后再逐键增加。三站传递所用连通性可用趋零正键逼近，差窗矩形的非零性和每个给定表的首根余量保证 (1)–(2) 传递。

## 任意同号实背景上的虚轴上盖

任取 $a\ge0$，则对 $0\le w\le b$ 有
$$
       \boxed{\quad
          \left|\frac{Z_G(a+i u\pm i w)}{Z_G(a+i u)}\right|
                         \le K_G(u,b).
       \quad}                                                       \tag{3}
$$
对每个诱导余图 $D$，按差窗 (1) 次行及 (1)，
$$
      |M_D(u\pm w)|\le M_D(u-w)
              = M_D(u)M_D(w)K_D(u,w)
              \le M_D(u)K_G(u,b).
$$
实标展开将模平方比写成上述余图比平方的概率平均，故得 (3)。$u+w$ 可已过根。这里的正负号取整张表的反号。

整体反号 $a\le0$ 时由翻号及共轭亦成立。$a$ 允许在给定坐标趋正无穷，分母的无零下盖用[正虚窗 (1)](../tube.md)。对固定有限站表及有限改键后取自由耗尽，(1)–(3) 传至题定原格。两份单独首根前的实际体窗或非负 Schwartz 窗用格胞实现时，(1) 的场序及 (3) 的有限实倾斜式可由整函数收敛取得。本页不假设任一极限删图的定义。

## 两种直接后果

先对有限图或原格有限站表。令 $Y=e^{i\sigma(u)}$，$N_a(P)$ 为 $E_a[Y\mid P]/E_a Y$ 的上确界模，$P$ 为有限站集。若 $b_i>0$ 于 $P$，对任意 $0<t_i\le\min(b_i,\pi/2)$，
$$
             N_a(P)\le K_G(u,b)\prod_{i\in P}\frac2{\sin t_i}.
                                                                    \tag{4}
$$
由[实部最小 (6)](../coefficient/minimum.md)，正实场 $a$ 下上确界在全正图样取得。用
$$
          {\bf1}_{\sigma_i=+}
             =\frac{e^{i t_i\sigma_i}-e^{-i t_i}}{2i\sin t_i}
$$
展开交事件，(3) 对其中所有子表给同一上盖，系数模之和至多 $\prod_i 1/\sin t_i$。给定的全正图样概率由 FKG 至少 $2^{-|P|}$，故得 (4)。这一步的 $K_G$ 只付一次。

反向若 $S$ 是给定后隔开 $u$ 与 $b$ 的记录（例如支撑分离时的中间壁），则
$$
                    K_G(u,b)\le N_0(S)/M_G(b) .                    \tag{5}
$$
因为先把 $Y$ 投到 $S$，再与 $e^{-i\sigma(b)}$ 配对。也可以取 $S$ 包含 $b$ 的支撑。这个上盖只涉及未加实场的原配分。

还有与 (3) 相同口径的另一侧。$0\le w\le b$ 时，
$$
          \frac{|Z_G(a+i u-i w)|}{|Z_G(a+i u)|}
                         \ge M_G(w).
                                                                    \tag{6}
$$
对每个 $D$ 用 $M_D(u-w)\ge M_D(u) M_D(w)$ 和 $M_D(w)\ge M_G(w)$，再取同一个红标概率平均。此方向没有分母随 $q$ 恶化的情形。
