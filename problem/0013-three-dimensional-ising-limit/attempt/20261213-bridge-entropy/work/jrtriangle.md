# 全程压差的二阶耗散与正三角权三阶矩

## 1　和式

采用[邻近尺度控制](jrdiss.md)、[定号稿 (4)](jrsign.md)、[双标记 Ward](jrward.md)、[任意壁 (5)](jrwall.md)及全部候选前提。仍在有固定短端、$h<2$ 的非固定实际 $X=X_v$ 上。以下为纸面候选。沿用 $E_X(r)=r^6 C_X(r)$、$G_X(s)=H(\delta_s v)-\kappa_Xs$。三球半径记为 $S$，$C_S^{(3)}$ 是三枚真实 Weyl 标记的分离连通三点测度。取三个物理弦长的平方除以 $4S^2$，记为 $a,b,c$。定义
$$
 \begin{aligned}
   F(a)&=\int_0^1\frac{t^2}{a+(1-a)t^2}\,dt,\qquad w(a)=aF(a),\\
   L(a,b,c)&=\sum_{\rm cyc} w(a)(b+c-a),\\
   \mathcal T_X(S)&=\int L(a,b,c)\,d C_S^{(3)} .
 \end{aligned}                                                     \tag{1}
$$
对互异三点有 $L>0$。$\mathcal T_X$ 只取**分离**三点，绝对收敛，且
$$
                   |\mathcal T_X(S)|\le C P_{2\gamma}(S)^{3/2} ,
                                                                    \tag{2}
$$
其中 $P_\mu(S)=\int_0^S(r/S)^\mu E_X(r)\,dr/r$，$\gamma$ 取[邻近尺度稿](jrdiss.md)中足够小的正数。

若长端固定，则
$$
 \boxed{\qquad
  G_X(\infty)=-\frac{\pi^2 V}{6}\int_0^\infty E_X(r)\frac{dr}r
               -\frac29\int_0^\infty\mathcal T_X(S)\frac{dS}S .
                   \qquad}                                       \tag{3}
$$
两个积分都绝对收敛。不假设长端固定时，对任意 $0<A<B$，
$$
  G_X(B)-G_X(A)
      =-\frac{\pi^2 V}{6}\int_A^B E_X(r)\frac{dr}r
           -\frac29\int_A^B\mathcal T_X(S)\frac{dS}S+O_X(1).
                                                                    \tag{4}
$$
误差不随区间长度增长。特别，若两端固定却 $G_X(\infty)\ge0$，则三角权三点的总积分必须严格负，负值的绝对值至少是平直能量积分的 $3\pi^2V/4$ 倍。权的正性并不证明三点本身有正号。

## 2　从逐半径 Ward 到三角形

先将[定号稿 (4)](jrsign.md)中的 $\chi$ 取为 $[0,2]$ 内任意光滑紧支截尾，$0\le\chi\le1$，总变差有界。用 $V s/2$ 乘该式，将球面和带因子 $g$ 的平直部分的差记为 $R_\chi(s)$。因为 $\psi_{xy}(z)=(b+c-a)/(1-a)$，$a$ 对应 $x,y$，该差为
$$
   -2\int_{S\ge s}\frac{s}{S}\!
       \int \frac{a\,(b+c-a)}{(1-a)^{3/2}}\,
              \chi(2\sqrt a\,S/s)\sqrt{(1-a S^2/s^2)_+}\,
                                         d C_S^{(3)}\frac{dS}S .
$$
在 $s\in[A,B]$ 用 $ds/s$ 积分，换积分次序并令 $z=s/S$。对有限 $S$ 截断后可直接做，因为固定紧半径段三次核有共同一次上盖，见[双标记第 2 节](jrward.md)。撤去 $S$ 的大端截断，原顺序可用同稿分区证明中的可和上盖，$s$ 在所取紧段，$\chi$ 固定。反序用下一节的可和上盖。再将三点按置换对称化，得
$$
      \int_A^B R_\chi(s)\frac{ds}s
        =-\frac23\int_0^\infty\int
                     \sum_{\rm cyc} w_{\chi,S}(a)(b+c-a)
                            \,d C_S^{(3)}\frac{dS}S ,               \tag{5}
$$
$$
 w_{\chi,S}(a)=
    \frac{a}{(1-a)^{3/2}}
        \int_{[A/S,B/S]\cap[\sqrt a,1]}
                    \chi(2\sqrt a/z)\sqrt{1-a/z^2}\,dz .
$$
形式上把全正轴恢复、$\chi$ 取一时，内积分为
$\sqrt{1-a}-\sqrt a\arccos\sqrt a$。除以 $(1-a)^{3/2}$ 即为 (1) 的 $F(a)$，可直接积分有理式验证，端点按连续延拓。

$F$ 正且递减，$F(1)=1/3$。三项的 $b+c-a$ 若有负者，只能对应最大边。故
$$
       L(a,b,c)\ge F(\max(a,b,c))\,
                \big[2(ab+bc+ca)-a^2-b^2-c^2\big] .
$$
中括号是三边为 $\sqrt a,\sqrt b,\sqrt c$ 的欧氏弦三角形面积平方的十六倍。三球上三个互异点不共直线，故严格正。这一步用**全程**内积分；没有把每个截尾权也称作正权。

## 3　统一去掉三个截断

对上式任意 $z$ 子区间，截尾权满足
$$
          |w_{\chi,S}(a)|\le C a,\qquad
              |w_{\chi,S}'(a)|\le C/(1-a),\qquad 0<a<1 .          \tag{6}
$$
首式由全权上盖，次式微分外因子直接得其部分。根号导数在全区间的绝对积分为
$\arccos(\sqrt a)/(2\sqrt a)$，乘外因子符合上盖。对 $\chi'$ 项用 $u=2\sqrt a/z$ 换元，$|\partial_a u|\,|dz|=z\,|du|/(2a)$，根号至多 $\sqrt{1-a}$，故由总变差上盖即得。若整个子区间在 $[0,d]$，$d\le1/2$，两式右侧还可乘 $C d$，因 $a\le d^2$ 时外因子无奇性，根号导数项乘 $a$ 至多 $C\sqrt a$，$\chi'$ 项用 $z\le d$。这一版本亦适用于 $\chi=1$。

以 $u$ 为最短物理边、$r$ 为最长物理边，令 $a$ 对应最短边。对称化后权的模至多
$$
                           C (u/S)^2(r/S)^2.                       \tag{7}
$$
事实上 $a$ 项以及另两项中乘 $a$ 的部分立即成立。余下为 $(w_{\chi,S}(b)-w_{\chi,S}(c))(c-b)$。若 $r\le S$，由 $|b-c|\le C ur/S^2$ 和 (6) 即得。若 $r>S$，则由 (6) 及有界性，
$$
 |w_{\chi,S}(b)-w_{\chi,S}(c)|
             \le C\frac{|b-c|}{1-\min(b,c)} .
$$
当右边的比小于 $1/2$ 时用导数，余下直接有界。又 $\sqrt{1-b},\sqrt{1-c}$ 表示另两边换成对跖点后的半弦长，差至多 $\sqrt a$，故 $|b-c|^2\le 4a(1-\min(b,c))$。得 (7)。在 $z\le d$ 时仍多因子 $C d$。

三点按 $u,r$ 分档，其体积至多 $C S^3 u^3 r^3$。[任意壁 (5)](jrwall.md)保留三枚曲振幅，按[邻近尺度 (6)](jrdiss.md)所得密度模至多
$$
     C u^{-6}r^{-3}(u/r)^e P_{2\gamma}(u)\,P_{2\gamma}(r)^{1/2} .
$$
使用时若 $r$ 或 $u$ 大于 $S$，按实际所选小固定比例球将相应 $P$ 的上端截至 $S$。于是乘 (7) 和体积后，每档费用至多
$$
         C(r/S)^{1-3\gamma}(u/r)^{e-1-2\gamma}
                                       P_{2\gamma}(S)^{3/2} .
$$
两层均可和，得 (2)，亦给任意截尾权的共同积分上盖。$S>2B$ 还多 $C B/S$，$S<A$ 为零，故 (5) 可去掉大端截断并令 $\chi$ 恢复为一。左侧在固定 $[A,B]$ 直接由球面正二点有限预算和可积平直项给支配。

## 4　端点和平衡

去掉 $\chi$ 后，
$$
      R(s)=N_X(s)+2\pi V\int_0^\infty K(r/s)E_X(r)\frac{dr}r ,
           \qquad K(u)=\frac{1-\sqrt{(1-u^2/4)_+}}u .
$$
若长端固定，$E_X$ 对数可积，由 (2) 的上盖及 $E_X$ 有界，(5) 两边可同时扩至全正轴。用 $\int K(u)du/u=\pi/4$ 及[邻近尺度 (3)](jrdiss.md)即得 (3)。

一般情形，(5) 的 $S\in[A,B]$ 内与全权之差只来自 $z<A/S$，当 $S>2A$ 就多 $C A/S$，其余只覆盖固定长度。$S>B$ 的费用也有相同对数可和尾。故右侧可换成 $-\tfrac23\int_A^B\mathcal T_X(S)dS/S+O_X(1)$。$K$ 有有限对数一阶矩，故其在区间上的积分与 $\pi/4$ 乘区间内平直能量积分相差 $O_X(1)$。最后由 $D J_X=3J_X-N_X$ 且 $J_X$ 有界，得到 (4)。

此式把近端的严格下降扩展为全程精确平衡。不论长端固定与否，三点项都由正几何权测量，并有 (2) 中过去能量的 $3/2$ 次幂。若要据此解决 C，还须控制这份有号三点总量，且须把终值接到只依赖固定端的物理量。
