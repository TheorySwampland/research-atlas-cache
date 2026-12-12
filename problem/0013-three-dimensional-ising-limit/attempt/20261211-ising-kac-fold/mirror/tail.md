# 对数长真支撑下的面读数截尾

逐枚题定实际磁切线。采用[真支撑配对 (1)](../modular/radius.md)、[任意条件的两组赔率 (4)](../modular/split.md#分开的两层壳)、[面间热核](../modular/wedge.md)及上游候选结论。此处 $P$ 可为任何真面条件期望。重点是对所有 $P$ 同时截断，且截断高度不随有限表的精细程度而变。

## 只用条件二阶矩

令 $q\to\infty$，$z_q\in L^2(\pi_q)$ 一致有界且普通能量紧，即
$\lim_{H\to\infty}\limsup_q\|\mathbf1_{D>H} z_q\|=0$。以 $\mathcal E_q$ 表真面半径 $r_q$ 外的记录，假设
$$
       r_q=o((\log q)^{3/2}),\qquad
       \left\|\mathbb E[|z_q|^2\mid\mathcal E_q]\right\|_2
                               \le Cq^B,\qquad B\ge0 .
$$
则
$$
 \boxed{\qquad
       \|\mathbf1_{|z_q|>q^{B+2}}z_q\|\to0,\qquad
       \sup_P\|\mathbf1_{|Pz_q|>2q^{B+2}}Pz_q\|\to0 .
       \qquad}                                                      \tag{1}
$$
对实部、虚部单独成立。对于半径小于 $r_q$ 的真实对称插入 $Z$，若 $z_q=Z\Omega$，可用 $\|Z^2\Omega\|\le Cq^B$。事实上任一外部有界乘法 $C$ 都满足
$\langle Z^2\Omega,C\Omega\rangle=\langle z_q,C z_q\rangle$，故所需条件二阶矩是 $Z^2\Omega$ 的外投影或其共轭。先保留余量，再穷尽外部。这里不要求 $Z$ 是有界算子。

写 $M=\mathbb E[|z_q|^2\mid\mathcal E_q]$。在 $M>q^{2B+2}$ 上，$|z_q|^2$ 的积分至多 $C^2q^{-2}$。令
$$
       A_q=\{|z_q|>q^{B+2},\ M\le q^{2B+2}\}.
$$
则 $\mathbb P(A_q\mid\mathcal E_q)\le q^{-2}$。给定 $\mathcal E_q$ 后，半径 $r_q$ 内真面资料与时间 $s>0$ 处的完整面 $Y_s$ 的联合条件律相对两条件边际积的密度至多
$\exp(C(1+r_q/s)^2)$。这是按直径 $c s$ 将内盘分片，调用正距比较 (4) 下方的分片计数，已知记录仅用一张平面，$Y_s$ 可先取有界片再穷尽。故
$$
      \mathbb P(A_q\mid Y_s)\le q^{-2}\exp(C(1+r_q/s)^2).
$$
取 $z_{q,H}=\mathbf1_{D\le H}z_q=e^{-sD}w$，$\|w\|\le e^{sH}\|z_q\|$。由真实 Markov 热核和条件 Jensen，
$$
      \|\mathbf1_{A_q} z_{q,H}\|^2
          \le \mathbb E[\mathbf1_{A_q}|w(Y_s)|^2]
          \le q^{-2}\exp(C(1+r_q/s)^2+2sH)\|z_q\|^2 .
$$
取 $s=(1+r_q)^{2/3}$。固定 $H$ 后指数为 $o(\log q)$，再用能量紧性送 $H\to\infty$。得第一式。截到高度 $q^{B+2}$ 的函数在任何 $P$ 下仍有这个上盖，超出两倍处原投影的模至多为余项投影模的两倍。由收缩性得第二式。更一般地，若原波只是离这种 $z_q$ 至多 $\epsilon$，则任意外投影都离某个同高度的截断至多 $\epsilon+o(1)$。

## 低虚度的实际入口

用 t16w [外投影 (1)–(3)](../../20261211-conformal-locality/light/exterior.md)的 $z_q$，改令虚度平方比位于任意固定 $I\Subset(0,1)$，保留 $1/r_q$ 的多项式上盖、实投影系数和各固定能量带的统一多项式上盖。下文用 $r_q$ 表该稿除数，不再表上节半径。采用 06 [小虚度双向管 (1)](../../20261211-c4-06-exterior-response/jet/below.md)与 07 [等虚度 (2)](../../20261211-ising-c4-07-radial-comparison/pole/record.md)，除数倒数 $1/r_q\le q^\eta$，$\eta$ 严格小于等虚度在充分高负图中的幂。

对任意 $\epsilon>0$，存在相应固定 $B_\epsilon$，使
$$
 \boxed{\qquad
       \limsup_{q\to\infty}\ \sup_P\
       \inf_{\|F\|_\infty\le q^{B_\epsilon},\ PF=F}
                    \|P\operatorname{Im} z_q-F\|\le\epsilon .
       \qquad}                                                      \tag{2}
$$
只需对删区中的有界正片加负半面使用 (2)。若 $P$ 给定两片联合资料，$F$ 可再取实有限乘积表，界限不变。两侧表的乘积律与实际联合律等价，使用 [06 相对覆盖 (2)](../../20261211-c4-06-exterior-response/jetcheck/row.md)。向两侧有限分割的条件期望逼近即可。

具体地，在 (2) 的证明中先把锐横频切口换成固定紧支的实位置卷积，得到新的固定光滑总窗。可先在横频上用平滑有界函数逼近，在跳点附近用固定能带上的 $b\,db\,dk$ 及内部带上盖，窄段损失一致小。去掉高能带只付原总窗的迅降，最后以逆 Fourier 核的有限总变差截去远尾。用同一个上盖取固定 $0<b_0<b_1<\infty$，舍去 $b$ 在该带外的部分，特别是 $b\to0$ 的 $b\,db$ 体积。两次替换的合计代价在普通范数下可小于 $\epsilon$。可保留一阶能量紧性。此处不必采用带接合中随 $q$ 变化的纵窗。

在 06 双向管中取与等虚度之差的零总量测度，乘固定分子系数，再除 $r_q$。等虚度部分先以 07 的负图余幂换成局域磁导数，余量在固定总窗上趋零。相对横频移位项按[正切口 (6)](../generator/cut.md)的磁腿分母在低带作一次差，普通范数至多 $C q^{\beta-3/2+\eta}$。全部高带用总窗及代表图的高阶分部。另扣的 $c_q/r_q$ 至多为固定幂，由 $M\le L_0$ 带上 $\Phi$ 的下盖和磁波普通范数即可。局域导数亦乘**同一** $b$ 台阶，用[对数真支撑稿的调制记录](../modular/radius.md#调制记录)中所述的带限台阶截断，$O(\log q)$ 内可取任意负幂精度。于是得到
$$
        \|\widetilde z_q-Z_q\Omega\|\to0,\qquad
        \|Z_q^2\Omega\|\le C_\epsilon q^{B},\qquad
        \operatorname{supp}Z_q\subset D_{C_\epsilon(1+\log q)} ,
$$
$\widetilde z_q$ 是改总窗后带台阶的波。这里 $D_l$ 表半径 $l$ 的真菱形，$B$ 固定。对称性用实组合，二次作用用 06 双向管 (1) 的共同光滑图。取 (1) 后用近似版，即得 (2)。

## 接到两岸的投影

在 [07 菱形 (1)–(8)](../../20261211-ising-c4-07-radial-comparison/pole/diamond.md)与[单纵窗 (1)–(4)](bank.md)下，取 $P$ 为 t16w 外投影稿 (3) 的两片，有限侧在多对数半径内。若相对覆盖数 $n$ 使 $q^{-\nu+\eta}\exp(Cn)\to0$，则
$$
                      \|P\operatorname{Im}z_q\|\to0 .               \tag{3}
$$
这里 $\nu$ 可取两岸差与抛物核估计的任意共同较小幂，$\eta$ 是除数损失。先固定 (2) 中的 $\epsilon$，确定截尾高度，在[单纵窗 (1)](bank.md)的正图误差中选任意足够大的精度，不改变菱形稿主项的 $\nu$ 和 $C$。用 (2) 的近似表与原虚部配对，表的二次范数一致有界，误差至多 $O(\epsilon)$。外投影稿 (3) 所用的窄密度消矩、局域磁导数及横窗撤除均保留，横窗可先固定至任给精度再撤除。窄密度本身以充分小的固定 $\tau>0$ 使 $q^{C\tau}$ 的图代价落在严格幂余内。最后送 $\epsilon\downarrow0$。这里取 (2) 的目的仅在控制菱形实边换腿，不能在整份主项上用 $q^{B_\epsilon}$ 替代二次范数。
