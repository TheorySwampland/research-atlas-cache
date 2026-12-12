# 有号纵向一次矩的对数系数

**ising-05，Lacia，候选证明。** 用[缩小面片 (1)](spot.md)、[半面全变差 (1)](exterior.md)、[半面估计 (3)、(5)](narrow.md)、[双侧面片 (1)](../evolution/spot.md)、[势 (7)–(8)](../boost/potential.md)、[零时应力 (3)、(5)](../boost/limit.md)、[双楔向量 (4)](../boost/strong.md)和各自候选输入。固定一枚实际切线。$B_\delta$ 把 $(u,v,y)$ 送到 $(\delta u,\delta^{-1}v,y)$，$\mathcal J$ 是原楔的模共轭，真面上为 $x$ 反射乘复共轭。用 $\mathcal D$ 表能同时写成左右楔平移光滑有界算子作用在真空上的向量。它稠密，且在 $\mathcal J$ 下不变。

## 结论

取 $\chi$ 为实偶光滑紧支窗，在零邻域恒为一，$g$ 为实光滑紧支横窗。令
$$
 f(x,y)=x\chi(x)g(y),\quad
 M_\delta(g;\phi,\psi)=
     \frac{\langle B_\delta^*\phi,L_f B_\delta^*\psi\rangle}
                    {\log(1/\delta)}
       \qquad (\phi,\psi\in\mathcal D).
$$
其中 $\langle u,L_f w\rangle=E_\pi\int f\,\overline{Du}\,Dw\,dM$ 为真面能量型。对每个固定 $g$ 和每列 $\delta\downarrow0$，可取子列，存在有界自伴算子 $Z_g$ 使
$$
 \boxed{\begin{gathered}
      M_\delta(g;\phi,\psi)\ \longrightarrow\
                 \langle\phi,Z_g\psi\rangle\qquad(\phi,\psi\in\mathcal D),\\
      \|Z_g\|\le C\|g'\|_1,\qquad
      [Z_g,e^{iH_l}]=0\quad(l\text{ 任意有界实 Borel}),\\
      \mathcal J Z_g\mathcal J=-Z_g,\qquad
      Z_g=P_g Z_g P_g ,\\
      P_g=\mathbf1_{\{b>0,\ |\operatorname{supp}\lambda\cap\{g'\ne0\}|>0\}} .
 \end{gathered}}                                                     \tag{1}
$$
支撑的长度用 Lebesgue 测度，$\lambda$ 含质心。$Z_g$ 不受 $\chi$ 选择影响。原始型只在 $\mathcal D$ 上取限，没有声称 $M_\delta$ 在 Hilbert 单位球上一致有界。

由 (1)，在任一 $\mathcal J$ 实向量生成的 $H_l$ 联合循环空间上，$Z_g$ 的压缩为零。事实上每个联合实谱投影 $P$ 与 $\mathcal J$ 对易，若 $\mathcal J\zeta=\zeta$，则 $\langle P\zeta,Z_g P\zeta\rangle=0$。对两个这样的谱片用强交换把它们换成交集即可。若 $\mathcal D$ 中一槽只见支撑长度为零的位置谱，另一槽任取 $\mathcal D$，则不取子列也有 $M_\delta\to0$。这些消去只限有号矩。

## 实时间应力

由零时公式 $L_f=T_{00}^M(f,0)+\mathcal U_f$。对实时间项，作推进换元后在应力三分量前出现
$$
              v\chi(\sqrt2\delta v)g(y)
$$
的权，分量依次为 $T_{vv},2\delta^2 T_{uv},\delta^4 T_{uu}$，图为 $u=-\delta^2 v$。在 $v=0$ 硬切两半，用[双楔公式 (4)](../boost/strong.md)在输出槽留下对真空波的配对。对正半轴
$$
 \left|\int_0^\infty v\chi(\sqrt2\delta v)e^{iwv}dv\right|
                       \le\frac{C_\chi}{(\delta+|w|)^2},\qquad
                  w=b-\delta^2a .
$$
这是一次范数和两次分部的上盖，负半轴相同。真空偏振总模至多 $C(b+\delta^2 a)^2$。故乘积至多 $C(1+a)^2$，在足够高阶平移图对偶一致有界。双代表又保持每一固定图，因此原实时间项在 $\mathcal D$ 两槽上为 $O_{\chi,g,\phi,\psi}(1)$。

## 势的一侧部分

令 $U_{ij}(z,h)=E[T^E_{ij}(z,h)\mid\xi]$，$z=(x,y)$，$q_{ij}=\partial_i\partial_j f$。由[势的恢复](../boost/potential.md#守恒恢复势)，每一项为以下真面乘法的配对积分，
$$
     W(q,h)=h^2\int q(z)U_{ij}(z,h)\,d^2z,\qquad \frac{dh}{h}.
$$
以下略去 $ij$。$h<\delta$ 的积分用该稿 (7)，两槽能量 $O(\delta^{-1})$，故为 $O(1)$。$h>1$ 用点壳 $C h^{-3}$，仍为 $O(1)$。只余 $\delta\le h\le1$。

记 $P_\pm$ 为给出同侧整半面的条件期望。将 $U$ 换成 $P_{\operatorname{sgn}x}U$ 的部分在 $M_\delta$ 中趋零。先述两条估计，
$$
 \begin{aligned}
 \left\|h^2\int q(z) U(z,h)\,d^2z\right\|_2&\le C\|q\|_2,\\
 \|(1-P_{\operatorname{sgn}x})U(z,h)\|_\infty
                   &\le C h^{-3}\min(1,(h/|x|)^p),\qquad p>1 .
 \end{aligned}                                                       \tag{2}
$$
首行由反射两点估计，次行是[半面估计 (5)](narrow.md)的单点式。对 $|x|\ge r>0$，次行也可用只给同侧 $|x|>r/2$ 的投影，常数一致。$|x|<r$ 的投影部分用 (2) 首行、两槽各自的双楔半面二次密度上盖及条件 Cauchy，配对至多 $C_{\phi,\psi,q}\sqrt r$。$|x|\ge r$ 的投影可改成只给同侧 $|x|>r/2$，误差至多 $C_q h^{p-1}r^{-p}$，在对数平均下趋零。新投影下的两槽乘积条件均值减常数按[全变差 (1)](exterior.md)在一次范数趋零，又有固定无穷范数上盖，故在二次范数趋零。由 (2) 首行及真空均值为零即得该部分消失。最后送 $r\downarrow0$。

## 余项的有界算子

令 $R(q,h)$ 表 $W(q,h)$ 中把 $U$ 换成 $(1-P_{\operatorname{sgn}x})U$ 后的真面乘法。由 (2) 次行，
$$
     \|R(q,h)\|_\infty
       \le C\int \sup_x|q(x,y)|\,dy,\qquad
     \|R(q,h)\big|_{|x|>Lh}\|_\infty
       \le C L^{1-p}\int \sup_x|q(x,y)|\,dy\quad(L\ge1).             \tag{3}
$$
第二式的竖线只限制位置积分。故 $q(0,y)=0$ 时范数趋零，先截 $|x|\le Lh$ 即可。$xx,yy$ 均属此例。混合项两份都可将 $q$ 换成 $g'(y)$，容许对非紧支的 $x$ 使用 (3)，差在零处为零且其余上盖仍成立。

于是全部可能的极限来自
$$
       Z_{\delta,g}=
        \frac2{\log(1/\delta)}
          \int_\delta^1 B_\delta R(g',h) B_\delta^*\,\frac{dh}{h} .
                                                                    \tag{4}
$$
这是有界自伴算子，范数至多 $C\|g'\|_1$。按弱算子抽取子列即得 (1) 的前两项，且不再依赖 $\chi$。因模共轭在真面上作纵坐标反射与复共轭，保持 $B_\delta$，由原能量型的奇性得 $\mathcal J Z_g\mathcal J=-Z_g$。也可直接在 (4) 用 $T^E_{xy}$ 的反射奇性。

## 横向谱

在 (4) 先限 $|x|\le Lh$。再把 $U$ 换成只给出以 $z$ 为中心半宽 $K h$ 方片的面记录后的预测。按[小片稿 (4)](../evolution/critical.md#中等高度的小片)中的点壳论证，$K$ 充分大时这一步在未投影的部分至多花 $C L K^{-p}\|g'\|_1$。在此截取的 $x$ 区间，原先减去的同侧投影部分直接由 (2) 首行得二次范数上盖 $C\sqrt{Lh}\|g'\|_2$，与双楔两槽配对后对数平均趋零。对于固定 $L$，其算子范数亦有 $C L\|g'\|_1$ 的上盖，故弱消失由稠密性延至全部两槽。

剩下的算子可换元 $x=h t$，是用 $dt\,g'(y)dy$ 积分的有界中心化乘法经推进后的共轭，$|t|\le L$。每项的原始读数是 $h^3$ 乘上述有限方片预测，有统一上盖，片位于 $|x'|<(L+K+1)h,\ |y'-y|<(K+1)h$ 内。预测可用原点处同一枚测试的空间平移，积分按弱配对。对任意固定 $t,y$，任一 $\delta\downarrow0$、$\delta\le h\to0$ 下的弱聚点由[缩小面片 (1)](spot.md)与所有 $H_l$ 强交换，并且压缩在 $P(y)$。故对固定两槽、固定 $l$，与 $e^{iH_l}$ 的交换子配对趋零。对 $1-P_g$ 中任一固定向量 $\zeta$ 亦有
$$
                  \int |g'(y)|\,\|P(y)\zeta\|^2dy=0
$$
由联合谱上的 Fubini，故一槽为此 $\zeta$ 时配对几乎处处趋零。取 $h=\delta^\theta$，$0<\theta<1$，对 $d\theta\,dt\,|g'(y)|dy$ 用支配收敛即得两类消失。事实上 $\theta\ge1/2$ 的部分按[双侧面片 (1)](../evolution/spot.md)对全部输入已趋零。最后先放大 $K$ 再放大 $L$，用 (3) 及上述有限片误差给出 (1) 余下两式。

**限制**　这里在原真面单位使用 $x\chi(x)$，相应的推进后纵权为有号一次矩。没有给出 $|x|$ 或单边条带的同样估计，故不能单独消去[对数条带的正能量](../sector/energy.md)。
