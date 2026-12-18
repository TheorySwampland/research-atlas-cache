# 一种跳长的逐圈预测，含任意有限个矩形孔

用[跳的起步](core.md)及其候选输入。以下采用 04 的[逐圈揭示 (13)、(19)–(23)][B]、[棱层传递 (3)–(6)][corner]，但跳长 $k$ 可变，每份跳只读两个站。为免把单点模长当成块模长，本页只在 $t\gtrsim k$ 上迭代，第一圈用[起步 (2)–(7)](core.md)。本页 $q$ 表矩次数。

## 量和结论

取 $R/k\to\infty$，$w^6\asymp\mathcal C_k/\mathcal C_R$，报告为[起步 (1)](core.md)的任意确定子表和允许的精度。单站精度按裸自旋计至多 $C/\mathcal C_R$。在 $\mathcal D$ 外冻结真自旋图样，$\mathcal D$ 是全格或轴向长方体，允许挖去固定数目上界的任意轴向长方孔。用条件先验，记 $M$ 为当前报告下预测。对 $S_i$ 或 $Z_i$，以一枚活动端为 $x$，$S_i$ 的另一枚端可以已知。写
$$
   H_{i,r}(T)=E[T_i\mid\mathcal Y,\sigma_{\mathcal D\setminus Q_r(x)}]
             -E[T_i\mid\mathcal Y_r],
$$
$\mathcal Y_r$ 只含触及 $\mathcal D\cap Q_r(x)$ 的当前报告，$\mathcal Y$ 为全部当前报告。给定外端后第一项也只需要这些报告及相应真实边界。两枚端点都冻结时差取零。全格无报告版记为 $H^0_{i,r}(T)$。

以 $1/2<a\le b<3/4$ 记滑动两界，$L_t=t/k$，$z_t=g_t/g_k$。定义
$$
 \begin{aligned}
     a_t&=L_t^{-1} z_t,\qquad d_t=w^3 L_t^{3/2} z_t,\\
     b_t&=K_1q^{12} w z_t^2+K_2 q^{36} w^2 z_t,\qquad A_t=a_t+b_t .
 \end{aligned}                                                       \tag{1}
$$
$d_t\asymp(\mathcal C_t/\mathcal C_R)^{1/2}$。记 $v=(\operatorname{dist}(x,\mathcal D^c)\vee k)\wedge t$，$j=(\operatorname{dist}(x,\text{孔棱})\vee k)\wedge t$，空集距离取无穷，$v\le j$。取 $1<\gamma<\min(\lambda_0,1/2+a)$，$\lambda_0>1$ 是[棱层稿][corner]的半空间指数。令
$$
              W_t=(v/j)^\gamma(g_t/g_j) A_v .
$$

固定 $q_0\ge32$。有固定大的 $C_0,K_1,K_2,K_W,K_Z$，充分小的 $\delta_0,\epsilon>0$，使 $C_0 k\le r\le \delta_0R$、$q_0\le q\le q_0(\delta_0 R/r)^\epsilon$ 时
$$
 \boxed{\begin{aligned}
   \|H_{i,r}(S)-H^0_{i,r}(S)\|_q&\le b_r
                                      &&\text{全格},\\
   \|H_{i,r}(S)\|_q&\le K_W q W_r
                                      &&\text{有壁},\\
   \|H_{i,r}(Z)\|_q&\le K_Z q z_r
                                      &&\text{全格和有壁}.
 \end{aligned}}                                                      \tag{2}
$$
全格 $H^0_{i,r}(S)$ 有确定上盖 $C a_r$。若 $r'$ 落在 $r$ 的固定倍数内，允许把比较盒改成包含 $Q_{r/2}$、含在 $Q_{2r}$ 的轴向长方体，使用时将半径上限相应缩小。后文只需固定倍数及固定 $q$。

## 一圈中另一端的平方和

对 $k\le t\le\delta_0R$ 置
$$
 \begin{aligned}
       s_t &=w L_t^{1/2} z_t,\qquad
       s_t^\partial=w L_t^{1-\gamma},\\
       j_t &=w^2 L_t^{3/2} z_t^2,\\
       Q_t &=C\,[s_t+K_1 q^{12} j_t+(1+K_2 q^{36})d_t] .
 \end{aligned}                                                       \tag{3}
$$
$Q_t^\partial$ 将 $s_t$ 换成 $s_t^\partial$。此处及下文 $C$ 可吸收固定倍矩阶、站腿常数及数目有界的变向。用 (2) 的较小半径输入，半径 $\asymp t$ 的外环中另一端的 $H$ 乘 $\alpha_i$ 后作平方和再开根，费用在全格至多 $C Q_t$，有壁至多 $C K_W q Q_t^\partial$。实际调用半径为 $t/L$，$L$ 是大固定数，改变上盖常数即可。

全格有 $O(t^3)$ 枚，(1) 直接给 (3)，站报告的权为 $O(w^3 k^{-3/2})$。有壁时由[棱层计数 (4)][corner]，每个 $v,j$ 二幂档至多 $C t j v$ 枚。中心若移到另一枚活动端只移动 $k$，计数仍成立。相对全体积上盖，第二项和第三项分别多乘
$$
            (j/t)^{1-b}(v/j)^{\gamma+1/2-2b},\qquad
            (j/t)(v/j)^{\gamma+1/2-b}.
$$
第一项单档至多 $Cw L_t^{1/2-a}(v/j)^{\gamma-1/2-a}$，先对 $v\ge k$ 再对 $j\le t$ 求和，得到 $C s_t^\partial$。故在壁距 $\le\delta t$ 的层内，第二、三项的平方和还各有严格的 $\delta$ 幂节省，第一项保留不变，$k/t$ 足够小即可。

以下各和按二幂。由 $\gamma>1$、$a>1/2$，
$$
       \sum_{k\le t\le r}(s_t+s_t^\partial)\lesssim w,\quad
       j_t=L_t^{1/2} z_t^{4/3}d_t^{2/3},\quad
       \sum_{k\le t\le r} d_t\lesssim d_r .                          \tag{4}
$$
故 $\sum_{t\le r} j_t\le C d_r^{2/3}$，还可用 $j_t\le C w^\eta$ 取某个 $\eta>0$，由 $L_t^{1/2-4a/3}$ 与 $w^2 L_t^{3/2}$ 插值可见。取 $\epsilon$ 足够小，$q^{200}(w+d_r^{2/3})$ 可由缩小 $\delta_0$ 及增大 $R/k$ 取得任意小。特别 $\sum Q_t^\partial$ 乘下文各固定次矩阶及已选常数均可吸收。

## 逐圈揭示

以半径 $t_0=C_1k$ 的盒为起点，$C_1\gg L C_0$，不足则截在 $r$。先读触及首盒的报告，以后逐次加倍到 $r$，每次新增报告只在距中心 $\asymp t$ 的外环。首组后的每一档都已充分分离，因为只有一种跳长。条件到半径 $r$ 的真外自旋记为给定 $\omega$，与未给定时的预测作差。每圈将新增报告精度从零以线性参数读足。在给定 $\omega$ 的创新下，按[逐圈稿 (20)][B]，对目标 $U$，随机项系数和总漂移分别为
$$
    \alpha_j[C^\omega(U,T_j)-C(U,T_j)],\qquad
           -\sum_j\alpha_j^2 C(U,T_j)(M^\omega T_j-M T_j).         \tag{5}
$$
$C,C^\omega$ 表当前条件协方差。符号不影响上盖。

在中心和新增位置各取半径 $t/L$ 的小盒。取 $L^\epsilon\ge128$，使以下的矩升阶均在归纳范围。已读的任一跳都不能同时触及两盒，给定两盒以外真自旋后内部严格独立。所以每个协方差可将两端替换为相应 $H$，正是[逐圈稿 (13)][B]。这只改写 (5)，不对变化的 $H$ 求导。近环 $t\asymp r$ 可在两先验下分别估计增量，不需以同一创新比较；给定 $\omega$ 的一侧域变成 $\mathcal D\cap Q_r$，不增加孔数。近环中心权在这个截取下至多改变固定倍数。只有外端可能遇到新壁，**此处须用 $Q_t^\partial$**。

为清楚起见，列出近环在全格的费用。用 (3) 和 (5) 的各自创新，至多
$$
                     C q^3 A_t Q_t^\partial .                       \tag{6}
$$
$a_t s_t^\partial=w z_t L_t^{-\gamma}\le Cw z_t^2$，因 $\gamma>b$。$a_t j_t=w^2 z_t L_t^{1/2}z_t^2\le C w^2 z_t$，$a_t d_t=w^3 z_t L_t^{1/2}z_t\le C w^3 z_t$。$b_t Q_t^\partial$ 用 (4) 的小量。若从 $t\ge A k$ 才计，$a_t s_t^\partial$ 在 $w z_t^2$ 外多得 $C A^{b-\gamma}$，其余两个也有严格的 $A$ 负幂。站目标则直接用 $z_t$ 乘 (3) 的有壁上盖。

在全格远环 $t\ll r$，对中心 $4t$ 内资料，两先验的密度差及偶部之差分别为 $O(\ell_t)$、$O(\ell_t^2)$，$\ell_t=g_r/g_t$。两端替代可以取同一份，因为 $4t$ 内条件核共同。若两个代入量是静态有界奇函数，则[逐圈稿 (22)][B]的同一分子分解结合[起步 (3)](core.md)给协方差差的 $q$ 范数上盖
$$
        C \ell_t(\ell_t+q^{1/2}w L_t^{3/2}z_t)
                     \|U\|_\infty\|V\|_\infty .                    \tag{7}
$$
这里把先验密度比的奇部乘 $UV$ 仍是静态奇函数。远环外端、中心的静态跳预测都有确定上盖，所以不需要对任意非有界单点套弱报告的 Bessel 估计。所有其余项只用 $C\ell_t$ 乘两端的 $4q$ 阶范数。漂移第二因子的加权平方和开根至多 $C\ell_t Q_t$，同样由两先验密度差得到。用 (5)、(7) 和 [预测鞅 (5)][B]，全格跳目标每圈费用至多
$$
 C q^6\ell_t
    [(\ell_t+w L_t^{3/2} z_t)a_t s_t+
          a_t (Q_t^{\rm rem}+s_t^2)+b_t Q_t] ,                     \tag{8}
$$
$Q_t^{\rm rem}$ 是 (3) 去掉 $s_t$ 的部分，平方漂移用 $Q_t^2\lesssim s_t^2+Q_t^{\rm rem}$。此处 $C$ 统一吸收 $q$ 改固定倍数后各次幂的数值常数。

核对 (8) 的求和。$\ell_t^2 a_t s_t=w z_r^2 L_t^{-1/2}$，第二项为 $w^2 z_r L_t z_t^2$，后者有严格余幂正是 $2a>1$。$\ell_t a_t j_t,\ell_t a_t d_t,\ell_t a_t s_t^2$ 分别等于 $z_r$ 乘
$$
           w^2 L_t^{1/2}z_t^2,\qquad w^3 L_t^{1/2}z_t,\qquad
           w^2 z_t^2 .
$$
最后 $\ell_t b_t Q_t$ 中的 $K_2$ 部分由 (4) 小量吸收，$K_1$ 部分除去 $K_1 q^{12} w^2 z_r$ 后，三种乘积的几何因子为
$$
         L_t^{1/2}z_t^2,\qquad
         K_1 q^{12} w L_t^{3/2} z_t^3,\qquad
                         (1+K_2q^{36})j_t .
$$
前两种有严格余幂，最后一种按 (4) 吸收。站目标按 $C q^4\ell_t z_t Q_t$ 即够。总之从 $t\ge Ak$ 才开始的全格跳增量，在固定 $q$ 下至多
$$
  C\big[w z_r^2+w^2 z_r A^{-\eta}
                  +w^2 z_r\,(w+\sum_{k\le t\le r}j_t+d_r)\big] .    \tag{9}
$$
其中常数可依赖已选的 $K$，不依赖 $A$。这里的 (9) 是除首组之外的各圈之和。

## 首组、孔和归纳次序

全格首组在远外端用[局部似然 (4)–(5)](core.md)，得 $C q^6(w z_r^2+w^2 z_r)$ 与站目标的 $C q^3 w z_r$。若 $r$ 只与 $C_1 k$ 可比，直接在给定、未给定两侧用[起步 (2)](core.md)，因为 $z_r$ 有固定正下界。这也包括未到首组即截断的情况。

有壁且壁距大于 $B r$ 时，先用全格结果。局部资料及所需外邻层在冻结先验下的密度比有固定上盖，第一项为同一函数，第二项只是各自的条件基线，故用条件收缩即可。此处 $B$ 为充分大的固定数。当壁距 $w_0\le Br$ 时，按[棱层稿 (3)][corner]取
$$
     \Lambda(t,r;j)=\left(\frac{t}{(j\vee t)\wedge r}\right)^{\lambda_0}
                         \frac{g_r}{g_{(j\vee t)\wedge r}} ,
$$
$j$ 在本式指真实到孔棱的距离。首半径改为 $w_0/(2B)$，前提是这个量大于 $C_1 k$，取整的固定改动无关。先使用远壁情形，再把起步量投到给定远端与未给定时，增量多乘 $C\Lambda$。这是因为初始 $H$ 只用此初始盒的边界与其固定倍邻域报告，给定半径 $r$ 的真外部和只给当前报告之间的均值差可用[棱层密度比 (3)][corner]，逐个条件比值写作分子除以分母；若两半径可比则只用条件收缩。

若 $w_0/(2B)\le C_1 k$，首组仍取 $C_1 k$ 或截在 $r$。与光滑块的区别是不能用 $S_i$ 自身的高阶矩。先给定 $Q_{3C_1 k}$ 外真图样，将目标替换成这层条件均值并减去无报告的域内均值。它在 $L^q$ 中至多 $C\sqrt q$。确实无报告时远图样改变中心磁化至多 $Cg_k$，即使还有共同的冻结图样也成立；局部报告的增量用[起步 (2)](core.md)。此替换量只读固定倍的首盒。于是同一密度比较给 $C\sqrt q\,\Lambda$。若 $r\lesssim C_1 k$，直接对半径 $r$ 用这两个估计即可。站目标同样处理。

以后壁区各环用一次密度差和有壁平方和。由[棱层稿 (6)][corner]的分段比较，
$\Lambda W_t\le C W_r$、$\Lambda z_t\le C z_r$。总增量至多 $C q^5 K_W^2 W_r\sum Q_t^\partial$，站目标至多 $C q^5 K_W K_Z z_r\sum Q_t^\partial$。这里的 $t$ 均在首半径以上。壁区首组常数只需全格及较小半径的远壁初值，不涉及有壁增量系数。

选择常数时，先定 $C_0,q_0,\epsilon,L,C_1$。取 $K_W,K_Z$ 足以支付固定初值、远壁比较和一倍已知的全格上盖。$(1)$ 中已把全格 $K_1,K_2$ 带入 $W$，故此时无须预估其大小。取 $K_1$ 支付所有不含 $K_1,K_2$ 的 $q^6 w z_r^2$ 项，再取 $K_2$ 支付不含 $K_2$ 且至多有 $q^{30}$ 的 $w^2 z_r$ 项。含 $K_2$ 的增量都有 (4) 小量或额外 $w$，最后缩小 $\delta_0$，取 $R/k$ 充分大，完成 (2) 的半径归纳。每一半径先证全格，再证有壁；升阶只在 $t/L$ 使用。站目标还得到全格的差估计
$$
     \|H_{i,r}(Z)-H^0_{i,r}(Z)\|_q
            \le C_q z_r\left(w+\sum_{k\le t\le r} j_t+d_r\right)   \tag{10}
$$
对固定 $q$ 成立。把最外盒改成可比长方体，只在最后固定倍数的近环截到其内部，中心小盒不触壁，外端参照同样的有壁计数即可。

[B]: ../../20261211-scale-information/colored/block.md
[corner]: ../../20261211-scale-information/screen/corner.md
