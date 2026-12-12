# 只检查最近邻的多盒全阶比较

ising-05 · Lacia。条件证明。采用[固定阶树式 (1)](tree.md)、09 [单盒各系数投影 (3)][distance]、[有号投影][odd]和[偶融合][even]。距离树可按 09 [近碰撞稿][collision]选取。这里允许近碰撞层级任意，逐个占用奇偶签名保留相对误差，对盒内全部 Taylor 阶同时求和。常数仍依赖盒数。

## 结论

沿用[多盒奇偶稿](mixed.md)的 $k\ge2$ 张原格角表 $a_i$、包络 $v_i$、盒心 $x_i$、半宽 $r_i\ge1$、$J_i=J(a_i)$、$q_i=J(v_i)$ 和每盒一次可选方向 $\mathcal D$。非负 $v_i$ 分别在首根前。只要求
$$
      l_i=\min_{j\ne i}|x_i-x_j|_\infty,\qquad
      \epsilon=\max_i(r_i/l_i+g_{l_i}q_i)\le c_k .
$$
则合窗在首根前，且对所有 $p_i=1,2$、$|p|+b$ 偶、$b=0,1$ 有
$$
 \boxed{\qquad
   \|\mathcal D(T_{b,p}-c_{b,p}\prod_i J_i^{p_i})\|_v
      \le C_k\epsilon^\gamma c_{b,p}
                  \left(\mathcal D\prod_i J_i^{p_i}\right)(v).
 \qquad}                                                          \tag{1}
$$
$T_{b,p}$ 是压力或磁荷里每盒次数正、奇偶由 $p_i$ 指定的全部项，$c_{b,p}$ 是[分离点稿](strict.md)在**实际这张中心表**上取 $[z^p]P_*$ 或 $[z^p]J_*$。不要求任何两段距离之比有界。逐盒削减、[均分选槽 (1)–(3)](mark.md)和固定体窗的切线传递与多盒稿相同。只占用某个子集时对该表使用 (1)，最近邻距离只会增大。

## 距离树与权

以全部盒心为根 $C_0$。对非叶 $C$ 写 $d_C$ 为其直径，$\lambda_C=g_{d_C}$。固定大常数 $L$，取 $h$ 满足 $c_k d_C\le h\le d_C$，使 $C$ 内无点距在 $[h/L,h)$。在 $\binom{k}{2}+1$ 个连续 $L$ 进尺度中必有一档可选。以距离小于 $h/L$ 分组，三角不等式保证传递性。各儿子 $B$ 的直径小于 $h/L$，不同儿子相距至少 $h$。取 $S_B$ 为以 $B$ 的一枚代表中心为心、半宽 $s_B=\lfloor h/8\rfloor$ 的格壁。各个儿子壁互不相交，嵌在母壁内部。取 $L$ 充分大，再取 $c_k$ 充分小，则每枚叶壁包住整份该盒的源，且
$$
         g_{s_B}\asymp_k \lambda_C,\qquad
         d_{\operatorname{parent}(i)}\asymp_k l_i .
$$
第二式因为点 $i$ 距母内其它儿子至少 $h$，距任一更早分出的点至少相应祖先的分离距离。

对任意次数表 $m_i\ge0$ 在每片叶置 $a_i'=m_i$。对非叶 $D$，若其中的总次数为零、奇数或正偶数，分别置 $a_D'=0,1,2$。以下 $a_D'$ 只是一个整数函数 $a_D'(m)$。定义
$$
   W_C(m)=\prod_{\substack{D\subseteq C\\D\text{ 非叶}}}
        \lambda_D^{\sum_{B\text{ 为 }D\text{ 儿子}}a_B'-a_D'},
   \qquad
   V_C(m)=\lambda_C^{a_C'} W_C(m)
             \quad(C\text{ 非叶}).                                 \tag{2}
$$
叶的 $W_i=1$。$V_C$ 也就是 $\prod_{B\text{ 为 }C\text{ 儿子}}\lambda_C^{a_B'}W_B$。以下是两个重要性质。

* 对任意分拆 $m=\sum_j m^{(j)}$，
  $$
         \prod_j V_C(m^{(j)})\le C_k^{|m|}V_C(m).
                                                                    \tag{3}
  $$
  将 $V_C$ 写成所有叶上 $\lambda_{\operatorname{parent}(i)}^{m_i}$ 的乘积，再乘所有真非叶后代 $D$ 上的 $(\lambda_{\operatorname{parent}(D)}/\lambda_D)^{a_D'}$。叶次数完全相加，内部的 $a_D'$ 次可加，括号内的比值由滑动幂至多为模型常数。若用轴向单调性可取 (3) 中常数为一。
* 将 $m_i>0$ 按奇偶压到 $p_i=1,2$，零处仍零，则
  $$
         W_C(m)=W_C(p)
            \prod_{i\in C}\lambda_{\operatorname{parent}(i)}^{m_i-p_i}
                              \quad(C\text{ 非叶}).                  \tag{4}
  $$
  这是因为所有非叶处的 $a_D'$ 保持不变。

## 点表的量级

若 $p_i\in\{0,1,2\}$，把 $p_i$ 枚独立标签放在对应中心。非空表 $I$ 均放在 $C$ 内，按总数奇、偶取 $a=1,2$。用[固定阶树式](tree.md)的记号，有
$$
                        B_I^{(a)}\asymp_k W_C(p).                  \tag{5}
$$
叶版显然，单站两标签有 $B^{(2)}=2$。下盖按树从儿子开始，将各儿子所余一份或两份奇组作三合一，每次按[树式 (1)](tree.md)得到至少 $c_k\lambda_C^2$，达到母点所需的 $a$ 份时恰好产生 (2) 中该层的权。

为证上盖按标签数归纳。偶表的 $B^{(2)}$ 在每个划分中是两份奇组相乘。用各自的归纳上盖及 (3)，两组 $a$ 之和恰为母表的二，故得到 $C_k W_C(p)$。奇表只含一枚标签时直接成立。奇表含至少三枚时至少占据两处，先缩到承载全部标签的最小树节点 $D$，其上单支没有产生权。此时标签直径与 $d_D$ 在仅依 $k$ 的倍数内可比。由[树式 (1)](tree.md)，$J_I$ 至多为 $C_k\lambda_D^2$ 乘三份奇组的乘积和。对各组用归纳和 (3)，三份 $a$ 之和比母表多二，正由 $\lambda_D^2$ 支付。有限划分总数只依赖 $k$。

特别在根上全部盒均活动时，$c_{b,p}$ 可由通常点角累积量读出。因
$$
       e^{\mathrm i t_i\sigma_{x_i}}
          =\cos t_i(1+\mathrm i\tan t_i\,\sigma_{x_i}),
$$
$\tan t_i$ 的一次项为 $t_i$ 且二次项为零，单盒对数项又无混合贡献。故点角的独立标签系数除以 $\prod_i p_i!$ 正是 $c_{b,p}$。用 (5) 和[树式 (1)](tree.md)的压力行得
$$
            c_{b,p}\asymp_k
                      \lambda_{C_0}^{a_{C_0}'-b} W_{C_0}(p).        \tag{6}
$$

## 给每一份叶消息另加计数变量

叶壁上的归一消息写作 $1+\mathrm i O_i+E_i$，另引入变量 $u_i$，取两组输入
$$
      A_i=1+\mathrm i u_i O_i+u_i^2 E_i,\qquad
      A_i^*=1+\mathrm i u_i m_i^* J_i ,
      \qquad m_i^*=E[\sigma_{x_i}\mid\sigma_{S_i}] .
$$
下文 $u$ 的次数为 $m$。以 $\|\cdot\|_{v,\infty}$ 表在角变量每个系数上先取图样上确界、再按 $v$ 作绝对和。记 $Q_m=\prod_i J_i^{m_i}$。若角表只含一部分叶，方向也只取该部分。对每个非根 $C$，将得到
$$
 \begin{aligned}
    \|\mathcal D[u^m] A_C\|_{v,\infty}
     +\|\mathcal D[u^m] A_C^*\|_{v,\infty}
      &\le K_k^{|m|} g_{s_C}^{a_C'} W_C(m)(\mathcal D Q_m)(v),\\
    \|\mathcal D[u^m](A_C-A_C^*)\|_{v,\infty}
      &\le \epsilon^\gamma K_k^{|m|}
                g_{s_C}^{a_C'} W_C(m)(\mathcal D Q_m)(v)
                                                   \qquad(|m|>0).
 \end{aligned}                                                       \tag{7}
$$
常数项均为一，第一行也只对 $|m|>0$ 读取。叶上 $s_i\asymp_k l_i$，可用半宽 $\lceil C \epsilon l_i\rceil$ 的中间壁及[单盒投影 (3)][distance]，给出 $m_i=1,2$ 两项。其余正次数在叶处为零。

对一个内部 $C$，写
$$
  U_C=\prod_{B\text{ 为 }C\text{ 儿子}} A_B,\qquad
  Z_C=E U_C,\qquad
  A_C=E[U_C\mid\sigma_{S_C}]/Z_C
$$
及相应的加星版本。根只用 $U_C,Z_C$，不立根壁。每次相除先按 $u$ 的形式级数操作。对 $U_C$ 的系数将各儿子的 (7) 相乘，得到
$$
   \|\mathcal D[u^m]U_C\|_{v,\infty}
             \le K_k^{|m|} V_C(m)(\mathcal D Q_m)(v).               \tag{8}
$$
相同估计给加星量，差则另得 $\epsilon^\gamma$，用乘积差逐份展开。对 $Z_C$ 取期望即可。此式在对 $Z_C$ 取倒数、对数，或将倒数乘 $U_C$ 后仍成立，允许逐层增大 $K_k$。确实，展开 $Z_C-1$ 的幂，每个非恒定因子的总次数至少一。固定 $m$ 分成有序非空次数表的方式至多 $(2k)^{|m|}$，可先排一列带颜色的槽再切段。每次分拆用一次 (3)，而按 Leibniz 公式分配方向后，非负比较式恰为 $(\mathcal D Q_m)(v)$。差只需另选一处因子代入差的界。所有代价至多按总次数指数增长，树的层数至多 $k-1$。

对非根 $C$，$[u^m]U_C/Z_C$ 按整个商取系数，正次数时居中，翻转图样的奇偶与 $|m|$ 相同，角变量导数不改变这一点。支撑在代表中心的 $O(d_C)$ 盒内。投到 $S_C$ 时，奇部由[有号投影][odd]多得 $C g_{s_C}/\lambda_C$，偶部由[偶融合][even]多得 $C(g_{s_C}/\lambda_C)^2$。两条件期望用同一真实零场壁边际，故对差也可直接投影。以 (2) 代回即得 (7)，归纳结束。

## 在根上求和

在根上压力的跨儿子部分为 $-\log Z_{C_0}$，磁荷为 $\ell(\operatorname{Im}U_{C_0})/Z_{C_0}$。当 $u_i=1$ 时，这些恒等式由逐层零场条件独立得到。根的远端泛函上盖为 $C/\lambda_{C_0}$。因此根上两种读数的每个 $[u^m]$，以及两种叶输入所给的差，都满足 (8) 的右边乘 $\lambda_{C_0}^{-b}$，差另乘 $\epsilon^\gamma$。

先核对代入 $u_i=1$。由 (3) 的乘积写法，
$$
            V_C(m)Q_m(v)\le
                     C_k^{|m|}\prod_{i\in C}(g_{l_i}q_i)^{m_i}.
$$
故每个 $Z_C-1$ 在全表包络处的绝对和小于 $1/2$。这些估计对角表同步缩小仍成立。每个真窗由叶至根的配分等于各叶配分与相应 $Z_C$ 的乘积，因而整段无零。各枚方向导数也可在 (8) 中求和，由下述估计或先略为增大单盒包络取得。

取根上全部叶活动的签名 $p$。每个 $m$ 的角系数在第 $i$ 盒的总次数与 $m_i$ 同奇偶，且正次数恰好对应 $m_i>0$。故只需 $m_i=p_i+2l_i'$。由 (4)、(6)、(8)，该项导数的绝对和至多
$$
      K_k^{|m|} c_{b,p}(\mathcal D Q_p)(v)
             \prod_i (m_i/p_i)(g_{l_i}q_i)^{2l_i'} .                \tag{9}
$$
只用了单盒幂求导式，零剂量处也成立。任意一枚 $l_i'>0$ 的项合计多得 $O_k(\epsilon^2)$。对 $m=p$，两份叶输入之差多得 $\epsilon^\gamma$。加星输入的整棵树可逐层消掉所有条件化及非根配分，压力保留加性单子树项，不含全体叶。由叶壁内条件独立，根上该项就是 $[u^p]P_*(u_iJ_i)$ 或 $[u^p]J_*(u_iJ_i)$。于是 (1) 成立，取 $\gamma\le1$。

固定 $k$ 的切线版本先对每个固定有限试验用原格形式，按[多盒稿末节](mixed.md#实际磁切线)传点表系数、磁荷和逐个有限部分和。各叶距离互不要求可比。常数 $C_k$ 不用于对盒数作无限求和。

[distance]: ../../20261211-ising-c4-09/rank/distance.md
[collision]: ../../20261211-ising-c4-09/rank/collision.md
[odd]: ../../20261211-tangent-uniqueness/higher/signed.md
[even]: ../../20261211-tangent-uniqueness/fk/fusion.md
