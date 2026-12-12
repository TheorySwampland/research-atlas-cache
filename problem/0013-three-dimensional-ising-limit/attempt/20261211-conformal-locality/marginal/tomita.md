# 同一空环上的两腿 Tomita 图与二次荷谱序

Lacia。与 03 讨论得到的路线。题定三维最近邻临界零场无限自由态的实际切线列 $X_i\to X$。采用[单轴支撑 (1)](wedge.md)、[光滑制备 (4)](tilt.md)、[过格 (1)、(5)](pass.md)、[总推进检验 (3)–(4)](pure.md)、03 [慢倍率 (1)–(4)][slow]、[分腿 (1)–(2)][column]、[有权乘子 (1)–(5)][weight]及各自候选输入。特别需要宏观换单位后的切线及面核仍适用这些输入。以下 $\mathcal T=P\mathcal T_n$ 是单轴两楔支撑部分。**不要求两份余量为零**。

## 结论

给定任一可数表 $v^j\in\mathcal T$，先在原超积中放进下文的一枚可分闭空间 $\mathcal V\subset\mathcal T$。对任意预定 $D_i\to_\omega\infty$，可选 $1\ll R_i\le D_i$，在宏观坐标 $(u,v_{\rm lab}/R_i^2,y_{\rm lab}/R_i)$ 的零时面上对整个 $\mathcal V$ 用同一空环。令
$$
 \begin{gathered}
   L:\mathcal V\longrightarrow
         \prod_\omega(\mathcal H_i\otimes\mathcal H_i),
                \qquad Lz=[\zeta_i],\\
   z_i\simeq F_i(\text{内},\text{外}),\qquad
           \zeta_i=F_i(\text{第一腿内},\text{第二腿外}) .
 \end{gathered}
$$
符号 $\simeq$ 表普通范数差趋零。各腿的 $a,b,k$ 均用原单位，$Q=b(Y^2+\Lambda^2)$ 和纵推进 $B$ 在两份单位相同。下标 $\Sigma$ 表两个原算子的张量和。则 $L$ 是等距，交织总平移和总纵推进，像在 $Q_{\Sigma,i}$ 的谱紧部分。取极限后有
$$
  \boxed{\qquad
        \mathbf1_{Q_\Sigma\le H} L\mathbf1_{Q\le H}
                          =L\mathbf1_{Q\le H}\quad(H\ge0),
        \qquad
        \|\sqrt{Q_\Sigma}Lz\|^2\le\|\sqrt Q z\|^2 .
                 \qquad}                                            \tag{1}
$$
谱窗是极限自伴算子的谱窗。尤其按闭型，
$$
        \langle z,(a+Q/2)z\rangle
            \ \ge\ \langle Lz,(a_1+Q_1/2+a_2+Q_2/2)Lz\rangle .       \tag{2}
$$
这里只需谱序，不需要两个荷作用在像上相等。

## 先选表，再选倍率

记 $J$ 为原楔模共轭，$S=J e^{-\pi B}$。$J$ 是面反射与复共轭，保持 $\mathcal T$，翻转 $B$，保持 $Q$，交换左右楔。将原表扩张到可分闭空间，使其约化 $J$、平移、纵推进和 $Q$ 的群。它们对 $\mathcal T$ 的约化用单轴支撑及[表示余量 (1) 前后](residual.md)。还可要求 $S$ 在 $\mathcal V$ 上有可数的图稠密表，由精确原楔有界制备
$$
      v=[P_i\Omega_i],\qquad Sv=[P_i^*\Omega_i],\qquad
        P_i\in\mathcal M_i(W_+),\quad\sup_i\|P_i\|<\infty             \tag{3}
$$
给出，且两份向量均在 $\mathcal V$。

确实可在每轮的普通稠密表上取有界右楔制备逼近，先做[光滑制备 (4)](tilt.md)的正侧 $Q$ 磨光及两个光向平移磨光，暂不做最后的 Gaussian。这两步给真空腿和伴随腿一致的动量图及 $Q$ 图，因正侧共轭及平移对伴随使用同一实核。再对纵推进按任一预定正宽度做 Gaussian 平均。两腿的图保留，另有纵推进连续模及右楔支撑，因此均在 $\mathcal T$。半圈等式在超积中成立，可先将两腿截到紧推进带，以连续窗读逐项 Tomita 公式，再令带宽趋无穷。对固定宽度的 Gaussian，真空腿上的磨光是从普通范数到 $S$ 图范数的有界映射，因 $e^{-\pi x}$ 乘 Gaussian 仍有界。故先逼近普通腿，再按可数宽度撤磨光，所得各表在图中稠密。每轮补入这些波、伴随和所列群的可数稠密参数轨道，再取闭包并迭代。最后的并在图上稠密也可由固定 Gaussian 下的普通稠密性看出。

现在才用 03 慢倍率稿选 $R_i$，取内半径 $l_i\to_\omega0$、外半径 $L_i\to_\omega\infty$ 的同一空环。下文可用圆盘或方片，略缩空环即可。两端记录的联合密度相对乘积为 $1+o(1)$ 一致，故 $L$ 良定义、线性且等距。03 分腿稿的同一列收缩 $C_i$ 在这些向量上实现 $L$。原平移和纵推进对任意紧参数段在宏观单位有共同有界几何，按该稿 (2) 得交织及像的共同连续模。特别 $B_{\Sigma,i}$ 谱紧。尚未在此步移动 $Q_i$。

## 从有权配对到两份向量

固定 $c>0$，取 $C>c,\ d>0,\ q>0$，其中 $c<C/(1+2Cd)$。写
$$
      V=e^{-id a+iq b}e^{iC Q}.
$$
在原列用同一公式得 $V_i$。对 (3) 的每一对取
$$
       X_i=V_iP_i V_i^*,\qquad x_i=X_i\Omega_i,\quad
       x_i^\#=X_i^*\Omega_i .
$$
这两份波在 $\mathcal V$ 分别为 $x=Vv,\ x^\#=VSv$，因而已在共同空环表的闭包中。$1\otimes X_i$ 正属[过格 (5)](pass.md#两份输出取同一曲率)的源代数。输出用
$\mathcal N_{c,i}=\mathcal M_i(W_{c y^2})^{\bar\otimes 2}$，写 $\boldsymbol\Omega_i=\Omega_i\otimes\Omega_i$。则
$$
 \boxed{\quad
       (Lx,Lx^\#)\ \text{可在直和普通范数中由 }
        ([Y_i\boldsymbol\Omega_i],[Y_i^*\boldsymbol\Omega_i])
           \text{ 逼近},\quad
       Y_i\in\mathcal N_{c,i},\quad \|Y_i\|\le\sup_i\|P_i\| .
      \quad}                                                         \tag{4}
$$
不将两个逼近的制备分开。

证明。先固定过格稿的小方块半径 $r$ 及环宽比例 $\delta$。把该稿的交换权记作 $D_i^{\rm sw}$，以下写成 $D_i'$。对 $Z_i=1\otimes X_i$ 及其伴随均有
$$
     \| Z_i D_i'\boldsymbol\Omega_i-
                    D_i' Z_i\boldsymbol\Omega_i\|\to_\omega0 .        \tag{5}
$$
事实上按 03 有权稿 (3)–(5)，对任一固定环片代数，$Z_i\boldsymbol\Omega_i$ 的态与同质量真空态在整个单位球上的差趋零。此处只用原波的空环，并不要求它预先在余量共同核中。该稿的条件密度证明对两端同在第二腿完全相同，积分的是同一腿的联合密度。亦允许波的范数趋零。交换权可先按 (3) 略去中心小孔和最远处，再按 (4) 在宏观真空腿强逼近。选零时面在 $x<0$、离原点有正距的小菱形，里面的两份代数与 $Z_i$ 对易。由宏观真空循环，用该小菱形中的一致有界列在真空腿上逼近略去两端的权重。由环片的单位球态差，逼近也适用于 $Z_i\boldsymbol\Omega_i$。先取超滤再送精度，撤去两端，得 (5)。所有乘子上盖可依赖固定 $\delta$。

用过格稿构造 $Y_i=\Phi_i(Z_i)$，$Y_i^*=\Phi_i(Z_i^*)$。若 $F_i$ 是 $x_i$ 的两端逼近而 $\zeta_i$ 是其分腿，则由该稿 (1)，
$$
 \begin{aligned}
   \langle\zeta_i,Y_i\boldsymbol\Omega_i\rangle
       &=\langle D_i'(\Omega_i\otimes F_i),
                     Z_i D_i'\boldsymbol\Omega_i\rangle+O_P(\delta^\nu)\\
       &=\|x\|^2+o_\omega(1)+O_P(\delta^\nu).
 \end{aligned}
$$
最后用 (5)、固定 $\delta$ 的有界性和整块换表的等距式。还需要上盖，不能只靠一份不消失的重合。按过格稿中的定义，$\Phi_i$ 是一个收缩夹取。先在格极限中把 $\widehat Z$ 作用在 $P T_+\boldsymbol\Omega$ 上，因与 $P$ 对易可丢掉 $P$ 作上盖，再向左乘与 $\widehat Z$ 对易的 $T_-$。由两步式得到
$$
        \|Y_i\boldsymbol\Omega_i\|
             \le \| Z_i D_i'\boldsymbol\Omega_i\|+C\delta^\nu\|Z_i\|
             = \|x\|+o_\omega(1)+O_P(\delta^\nu).
$$
故分腿与所得真空腿的距离在超积中至多 $C_P\delta^{\nu/2}$。伴随同证。令 $\delta\downarrow0$ 得 (4)。这里的 $O_P$ 只读制备范数和固定几何，没有随环厚变动的隐常数。
## 先取两腿的二次荷紧性

在两腿整个超积记 $P_Q$ 为 $Q_{\Sigma,i}=Q_{1,i}+Q_{2,i}$ 谱上端紧的投影。它与总推进的每一实群元对易，也保留总推进谱紧性，因为有界推进只以有界倍率搬运 $Q_{\Sigma,i}$。对 (4) 中 $Lx$，设 $y=(1-P_Q)Lx$。它仍有共同推进连续模，每个有限 $Q_{\Sigma,i}$ 带的质量均消失。按[单侧检验 (3)–(4)](pure.md#总推进)，把热算子中的 $Y_i$ 改成 $Q_{\Sigma,i}$，任意一致有界的 $\mathcal N_{c,i}$ 真空腿与 $y$ 正交。具体在 $y$ 上先加固定的光滑紧总推进谱窗，移到四分之一圈后出现 $e^{-c Q_{\Sigma,i}}$，由 $y$ 在有限实推进区间上一致逃离每个固定荷带而消失。撤去谱窗即得。因此 (4) 蕴含 $P_Q Lx=Lx$。对同一组固定参数，$V$ 为 $\mathcal V$ 的酉，(3) 普通稠密，故
$$
                          P_Q L=L .
$$
此处无需第二腿零能或 $Q_1,Q_2$ 在分腿前已有任何传递公式。

## 宽度相同的 Tomita 图

在两腿的总推进、总二次荷谱紧空间上写 $J_\Sigma=[J_i\otimes J_i]$，$S_\Sigma=J_\Sigma e^{-\pi B_\Sigma}$。该空间对这些群和反射约化，因推进伸缩二次荷，反射保持二次荷且反转推进生成元。两腿有总能量紧性时亦可只用更大空间中的此定义。由 (4)，
$$
         S_\Sigma e^{-ic Q_\Sigma} L Vv
                         = e^{-ic Q_\Sigma} L V Sv .                 \tag{6}
$$
确实在每一项把制备以 $e^{-icQ_{\Sigma,i}}$ 共轭回普通双右楔，真空固定。两腿乘上 $e^{-ic Q_{\Sigma,i}}$ 后仍按普通范数逼近相应目标，因目标荷谱紧。对任一 $\chi\in C_c^\infty(\mathbb R)$，在逐项共轭后的真空腿和伴随腿之间使用
$$
      (\chi e^{-\pi\,\cdot})(B_{\Sigma,i})\,w_i
                        =\chi(B_{\Sigma,i})J_{\Sigma,i}\,w_i^\# .
$$
两乘子均有界，先去普通范数误差，目标有推进谱紧性故可读极限演算。最后穷尽紧谱，得 (6) 及左槽的定义域。这避免了对任意原列近似施加无界的半圈算子。

固定 $c$，让 $C\downarrow c$、$d,q\downarrow0$，保持上述严格不等式。$V\to e^{icQ}$ 强。由闭图，再用 (3) 的图稠密性，得
$$
          S_\Sigma L_c v=L_c Sv,\qquad
              L_c=e^{-icQ_\Sigma}L e^{icQ},
                       \qquad v\in\operatorname{Dom} S|_{\mathcal V}.
                                                                    \tag{7}
$$
所有几何参数在撤掉 $\delta$ 以后才合并，不需要两套门的余量在 $C\downarrow c$ 时统一。

## 从条带到谱窗

由 (7) 有 $\|e^{-\pi B_\Sigma}L_c v\|=\|e^{-\pi B}v\|$。所以
$$
          s\longmapsto e^{isB_\Sigma} L_c e^{-isB}
$$
在 $0<\Im s<\pi$ 有解析收缩延拓。具体在两槽先取紧推进谱，实边收缩，顶边用 (7) 得收缩，三线后按稠密性去掉两截断。实边上由 $L$ 的推进交织，恰为
$$
               e^{-ic e^s Q_\Sigma} L e^{ic e^s Q} .
$$
以两端各自的紧荷谱测试，上式在任意紧复参数段解析。由实边唯一性移到 $s=i\pi/2$ 后，沿输出端有限谱窗穷尽，得到
$$
         \boxed{\qquad
           \|e^{c Q_\Sigma} L e^{-cQ}w\|\le\|w\|
                       \quad(c>0,\ w\in\mathcal V).
                \qquad}                                             \tag{8}
$$
输入先取紧荷谱，再由闭图扩张。对于 $Q\le H$ 的输入 $z$，代 $w=e^{cQ}z$，在 $Q_\Sigma>H+\epsilon$ 的像范数上得到 $e^{-c\epsilon}\|z\|$。令 $c\to\infty$、$\epsilon\downarrow0$ 即得 (1) 首式。对一般 $z$ 分成 $Q\le H$ 与其余两段，得
$\|\mathbf1_{Q_\Sigma>H}Lz\|\le\|\mathbf1_{Q>H}z\|$。按 $H$ 积分得 (1) 次式。平移交织给 (2)。

**后接。** 对充分慢的倍率，物理弱零输入的第二腿真空投影消失，见 03 [变尺度二择][angle]。若第一腿也无真空质量，则两份外横轴各贡献 $1/2$ 的振子下界。这里无需把两个单独旋转的生成元强行拆成同一极限空间中的强连续群。

[slow]: ../../20261211-ising-c4-03-even-channel/remote/slow.md
[column]: ../../20261211-ising-c4-03-even-channel/remote/column.md
[weight]: ../../20261211-ising-c4-03-even-channel/remote/weight.md
[angle]: ../../20261211-ising-c4-03-even-channel/remote/angle.md
