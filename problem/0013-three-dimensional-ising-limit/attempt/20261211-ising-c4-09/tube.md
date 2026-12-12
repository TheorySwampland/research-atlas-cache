# 任意实场下铁磁 Ising 的虚场无零域

本端 ising-c4-09。任意有限零场铁磁 Ising 图上的候选证明。采用 [有限图删图系数](../20261211-conformal-locality/choice/magnetic/delete.md) 及经典多变量 Lee–Yang 定理。思路受 [Ding–Song–Sun 的边界影响比较](https://arxiv.org/abs/2107.09243) 和 [Abdelghani、Bauerschmidt、Bodineau、Dagallier 的抛物型证明](https://arxiv.org/abs/2609.08980) 启发。两文的实场结论不作为虚场论证的前提。本稿只对正虚窗及其整体反号给出结论，逐站各自改虚部符号的问题另论。

## 结论

固定有限图 $G$，每条边耦合有限非负，$Z(z)=E_0 e^{z\cdot\sigma}$，$M(v)=Z(\mathrm i v)$。令
$$
 \mathcal D_G=\{v\ge0:\ M(sv)>0\text{ 对 }0\le s\le1\}.
$$
对任意 $v\in\mathcal D_G$ 与任意实向量 $h$，有
$$
 \boxed{\quad |Z(h+\mathrm i v)|\ge Z(h)\,M(v)>0.\quad}             \tag{1}
$$
令 $a_j=\partial_{z_j}\log Z$，则
$$
       0\le\operatorname{Im} a_j(h+\mathrm i v)
                   \le\operatorname{Im} a_j(\mathrm i v)=:q_j .    \tag{2}
$$
此外相位 $\phi(h)=\arg Z(h+\mathrm i v)$ 从 $\phi(0)=0$ 连续提升。对 $b\ge0$ 且 $\phi(b)<\pi/2$ 有
$$
 \boxed{\quad U(b,h):=\tfrac12[\phi(b+h)+\phi(b-h)]
                                \le\phi(b).\quad}                  \tag{3}
$$
随着虚场从零沿 $sv$ 连续增加，(1) 保证得到的相位正是这份提升。因 $Z(-h+\mathrm i v)=\overline{Z(h+\mathrm i v)}$，$\phi$ 为奇函数。故 (3) 控制沿任意实背景 $h$ 的有序增量 $\phi(h+b)-\phi(h-b)$。相位不是模 $2\pi$ 的值。

由 [坐标角稿 (1)–(5)](angle.md)，(1) 蕴涵首根倒数在非负正交锥上凸，$C(v)=-\nabla^2\log M(v)$ 逐坐标按矩阵序非减，即
$$
             C(v)\succeq C(0),\qquad \partial_j C(v)\succeq0 .     \tag{4}
$$
探测方向可有任意符号。此结论没有断言 (4) 在每一个 Taylor 系数上都成立。

## 有限图输入

* 删站或删键并舍弃相应的虚场后仍在首根前。保留下来的每一站上 $q_j$ 不会增加。这是 [删图稿 (2)–(3)](../20261211-conformal-locality/choice/magnetic/delete.md) 对 $-\log M_G+\log M_{\rm sub}$ 的非负 Taylor 系数及其一阶导数。沿非负射线在首根以前收敛，见 [坐标角稿](angle.md)。此处也允许一个新添站的虚场取零。
* 若 $Z(b+\mathrm i w)\ne0,\ b\ge0$，则 $\Re a_j(b+\mathrm i w)\ge0$。确实在严格正实部时，固定其余站，把本站分子写成 $A e^{z_j}+B e^{-z_j}$，其中 $A\ne0$ 来自固定本站为正后余图仍有严格正实部。由多变量 Lee–Yang 有 $|B/A|\le1$。再用连续性取其余情况。
* 连通图上，若 $\Re z\ge0$ 且至少一站实部正，则 $Z(z)\ne0$。这里给出从严格正实部到该版本的补充。取一站 $j$ 满足 $\Re z_j>0$。删去它后，固定该站为正所给出的系数 $A$ 是余图加邻接实场的配分乘正常数。每个余图分量至少有一站实部正，按站数归纳 $A\ne0$。由上一条系数比较的连续性 $|B|\le|A|$，故原图配分非零。连通均按正键定义。

以下对**所有图**按站数归纳，先取 $v$ 每站严格正。零坐标在末节补齐。空图显然。对一张 $n$ 站图，要依次证明 (1)、(2) 和 (3)，其中前两项只使用更小图的结论。

## 删站后由相位得到无零域

固定 $j$，$\widehat G=G-j$，$J$ 为从 $j$ 接向余图的键向量。用帽号表示余图在 $v_{\hat j}$ 的量。按归纳，余图在所有实场上无零且 $\widehat\phi$ 逐站非减。对 $sv$ 连续取相位，
$$
        M_G(sv)=c\,|Z_{\widehat G}(J+\mathrm i s v_{\hat j})|
                       \cos(sv_j+\widehat\phi_s(J)),\qquad c>0 .
$$
故 $0\le\widehat\phi(J)$ 且 $v_j+\widehat\phi(J)<\pi/2$。两项条件配分非零，半相位差
$$
       \theta=v_j+\tfrac12
         [\widehat\phi(h_{\hat j}+J)-\widehat\phi(h_{\hat j}-J)]
$$
满足 $0<v_j\le\theta\le\theta_0:=v_j+\widehat\phi(J)<\pi/2$，上界用余图 (3)。从而原图配分不为零，并有
$$
     a_j(h+\mathrm i v)=\tanh(x+\mathrm i\theta),\qquad
     x=h_j+\tfrac12\log
         \frac{|Z_{\widehat G}(h_{\hat j}+J+\mathrm i v_{\hat j})|}
              {|Z_{\widehat G}(h_{\hat j}-J+\mathrm i v_{\hat j})|}.
$$
所以
$$
  0< y_j(h):=\Im a_j(h+\mathrm i v)
       =\frac{\sin 2\theta}{\cosh 2x+\cos 2\theta}
       \le\tan\theta_0=q_j.                                        \tag{5}
$$
此论证对 $sv,\ 0<s\le1$ 同样成立。沿 $sv$ 积分 $\partial_s\log|Z(h+\mathrm i s v)|$，用 (5) 得 (1)。相位 $\phi$ 逐坐标递增，因为 $\partial_{h_j}\phi=y_j$。后面还用到圆的恒等式
$$
        |a_j(h+\mathrm i v)|^2
        =1-2(\cot 2\theta)y_j(h)
        \le 1+q_j y_j(h).                                         \tag{6}
$$

## 对实增量的支撑归纳

现在 (1)、(2) 在 $n$ 站的全部图上已证。证明 (3)，对 $b$ 的非零坐标数再归纳。$b=0$ 时相等。若只有 $b_j>0$，固定其余实背景，沿 $j$ 坐标积分 (5)。右侧作为 $x$ 的函数为偶，随 $|x|$ 非增；长 $2b_j$ 的区间的半积分至多
$$
           \arctan(\tanh b_j\,\tan\theta)
                  \le\arctan(\tanh b_j\, q_j)=\phi(b_j e_j).
$$
以下设至少两站 $i,j$ 的 $b$ 坐标为正。对不连通图，只要删去分量后参考相位仍在所需范围，按分量相加即可。实际上每一分量的参考相位都非负，故该条件成立。也可将图加小正键连通再取极限。以下取连通宿主。

### 相位的删站比较

若 $\phi(b)=c<\pi/2$，有
$$
               \phi_{G-k}(b_{\hat k})\le c\qquad(k\in G).          \tag{7}
$$
给原图加一枚无虚场的新站 $o$，用 $b$ 接到各站。因 $s\mapsto\arg Z(b+\mathrm i sv)$ 非减，由 $\Re a_l\ge0$ 和 $v_l\ge0$，新图在 $(0,v)$ 处于首根以前。$o$ 上的虚磁化为 $\tan c$。在新图中删去 $k$ 后同样处于首根前，$o$ 的虚磁化不增。余图相位从零连续提升，由新增站配分的余弦表达式可知仍在 $[0,\pi/2)$，这给 (7)。

### 实背景无穷大与大增量

将 $h$ 的每个坐标紧化为 $[-\infty,+\infty]$。在任一紧的有限键参数区间上，只要 $v$ 留在首根前，$\phi(h)$ 连续延拓。确实将配分除以 $Z(h)$，固定 $sv$ 后其值为有限个构型相位的概率平均，允许钉定自旋，模由 (1) 下盖。沿 $s\in[0,1]$ 的提升也连续。在 $h_k=\pm\infty$ 时，$U$ 中的两项把该站分别钉成相反值，相位中的 $\pm v_k$ 抵消，只把其它实背景从 $h_{\hat k}$ 改成 $h_{\hat k}\pm J_{k,\cdot}$。故由 (7) 和余图 (3)，
$$
                U(b,h)\le c\qquad(\exists k:\ |h_k|=\infty).       \tag{8}
$$

若 $b_k$ 很大，可用 $\phi$ 对实坐标单调，把两项中的该站同时增至 $+\infty$。记 $\phi_\infty(b)=v_k+\phi_{G-k}(b_{\hat k}+J_{k,\cdot})$。则
$$
            0\le\phi_\infty(b)-\phi(b)
                           \le\arcsin(e^{-2b_k}) .                 \tag{9}
$$
确实对参考向量 $b\ge0$，由 Lee–Yang 的单站系数模比至多一，变化量是 $1$ 与模至多 $e^{-2b_k}$ 的扰动之和的辐角绝对值。若右端小于 $\pi/2-c$，余图上可用 (3)，从而
$$
                   U(b,h)\le\phi_\infty(b)
                                \le c+\arcsin(e^{-2b_k}).
$$
先对有限 $h$ 做，再按连续性延拓。在 (9) 中让该实坐标从 $b_k$ 连续增至无穷，扰动后的数始终在右半平面，取主辐角与提升连续一致。这一界不依赖图上键强。

## 增强一条键

反设存在 $(G,v,b,h)$ 使 $U(b,h)>c=\phi(b)$。固定正增量站 $i,j$，将它们之间的键强 $t$ 从原值 $t_0\ge0$ 增大，允许原来没有该键。记相应相位为 $\phi_t$，配分为 $Z_t$，另记 $M_t=Z_t(\mathrm i v)$。取从 $t_0$ 开始满足 $v\in\mathcal D_{G_t}$ 的最大区间 $[t_0,T_*)$。在此范围内只允许 $b_i,b_j$ 变化，要求
$$
                             \phi_t(b)=c .
$$
若 $b_i$ 或 $b_j$ 到零，由实增量支撑归纳 $U_t\le c$。选取 $R$ 大于两个初值，使 (9) 在 $b_i$ 或 $b_j$ 等于 $R$ 时的误差小于初始正缺口的四分之一且小于 $\pi/2-c$。将这两个坐标限于 $[0,R]$。这里 $U_t$ 下标表示调用的图，时间导数写 $\partial_t U$。

### 切向二阶公式

写 $x_k(h)=\Re a_k(h+\mathrm i v)$，$y_k=\partial_{h_k}\phi_t$ 如 (5)。在固定场处对键强求导，利用自旋平方为一，
$$
  \partial_t\phi_t=\partial_{ij}\phi_t+x_i y_j+x_j y_i,
         \qquad \partial_{kk}\phi_t=-2x_k y_k .
$$
按当前参考值设
$$
       r=y_j(b)/y_i(b)>0,\qquad
       L=\tfrac12(r\partial_{ii}-2\partial_{ij}+r^{-1}\partial_{jj}).
$$
$L$ 是在当前点沿 $(\sqrt r,-1/\sqrt r)$ 的常系数二阶算子，求导不作用到 $r$。该方向与参考等相位曲线相切。于是
$$
 \begin{aligned}
   (\partial_t+L)\phi_t(b)&=0,\\
   (\partial_t+L)\phi_t(u)&=
       (x_j(u)-r x_i(u))y_i(u)
                    +(x_i(u)-r^{-1}x_j(u))y_j(u).                 \tag{10}
 \end{aligned}
$$
对 $U=U_t(b,h)$，$L$ 作用于 $b$ 坐标。在 $h$ 的内部极大点，$y_k(b+h)=y_k(b-h)$，所以
$$
       (\partial_t+L) U=d\cdot\nabla_b U,\qquad
       d=(\bar x_j-r\bar x_i,\ \bar x_i-r^{-1}\bar x_j),
       \qquad d\cdot\nabla_b\phi_t(b)=0 .                           \tag{11}
$$
横线为两端算术平均，梯度只取 $i,j$ 坐标。

### 区间末端发生首根碰撞

若 $T_*<\infty$，则 $M_t\to0$。这是因为首根连续且首次离开首根前开集必在终点遇到根。若 $T_*=\infty$，极限图将 $i,j$ 合并，原来的两处虚场相加，归一配分沿 $sv$ 局部一致收敛。由实根性和 Hurwitz，极限图仍在首根前，或恰在首根。先处理 $M_t\to0$ 的两种情况。

此时所有 $q_k\asymp 1/M_t$。事实上极限图连通，固定任何站为正后余图带非负实场，每个分量有一个实部正的站。由有限图输入，其配分非零。因 $\sqrt{M_t^2+|\partial_{v_k}M_t|^2}$ 是该条件下特征函数的模，极限不为零。合并站的任一原坐标导数均对应合并站导数。由 $\phi_t(b)\ge\phi_t(b_k e_k)=\arctan(q_k\tanh b_k)$，约束迫使 $|b|_1=O(M_t)$。令 $Q=\sum b_k q_k$，在零实背景下展开到一次得
$$
            Z_t(b+\mathrm i v)/M_t=1+\mathrm i Q+O(M_t),
                       \qquad Q\longrightarrow\tan c.
$$
该相位按沿 $b$ 的线段取值，因整个线段同样有上述展开。

对任意有限 $h$ 写 $l=\sum b_k a_k(h+\mathrm i v)$，$y=\Im l$。由 (5)、(6) 和 Cauchy–Schwarz，
$$
              0\le y\le Q,\qquad
              |l|^2\le Q\sum b_k |a_k|^2/q_k
                                      \le Qy+O(M_t^2).             \tag{12}
$$
对于 $-1\le s\le1$，由 (1) 及 $|\sigma_k|=1$，
$$
      \frac{Z_t(h+s b+\mathrm i v)}{Z_t(h+\mathrm i v)}
                          =1+s l+O(M_t).
$$
误差对所有实背景一致，因展开余项至多 $C |b|_1^2 Z_t(h)$，分母至少 $M_t Z_t(h)$。沿任意列取 $l$ 的极限 $l_*$。由 (12)，若 $y_*=\Im l_*=0$ 则 $l_*=0$，否则整段 $1+s l_*$ 不过零。故 $U$ 的极限是 $\tfrac12(\arg(1+l_*)-\arg(1-l_*))$，辐角沿该线段从一开始。若 $y_*>0$，两角之差在 $(0,\pi)$，其余切满足
$$
        \frac{1-|l_*|^2}{2y_*}\ge
                  \frac1{2\tan c}-\frac{\tan c}{2}=\cot(2c).
$$
这里 $c>0$，因为 $b\ne0$ 且每一站 $v_j>0$。故上极限至多 $c$。这说明当区间末端发生碰撞，所有满足参考约束的 $U$ 都一致有上极限 $\le c$。紧化边界另由 (8) 处理。

### 极大点矛盾

若发生上述碰撞，选取有限的 $T<T_*$，使末截面 $t=T$ 上所有可行点都有 $U\le c+$ 初始缺口的四分之一。若未发生碰撞，则 $T_*=\infty$ 且合并图首根前有严格余量，以下常数可在全部 $t\ge t_0$ 上统一，随后再选 $T$。

在所用区间内，$|x_i|,|x_j|$ 对所有实背景有共同上盖，由 (1) 和 $|\sigma_k|\le1$。在参考参数的紧盒上 $r$ 有正下界及有限上界。有限时间由 (5)，无限时间再用合并图的 (5) 及紧盒上一致收敛。无限时间无碰撞时 $U$ 本身也一致有界，可在 $s v$ 上从 $s=0$ 积分相位，用 (1) 及 $\inf_{t,s}Z_t(\mathrm i sv)>0$。

选定 $K$ 足够大，$\psi(b)=e^{K b_i}$。对上述全部参数，(11) 中的漂移满足
$$
              L\psi-d\cdot\nabla\psi
                 =e^{K b_i}(r K^2/2-d_i K)\ge1.                  \tag{13}
$$
取 $\epsilon>0$ 使 $\epsilon e^{KR}$ 小于初始缺口的四分之一，取 $0<\delta<\epsilon$。考虑
$$
                  U+\epsilon\psi-\delta(t-t_0)
$$
在 $t_0\le t\le T$、$0\le b_i,b_j\le R$、$\phi_t(b)=c$ 和全部紧化实背景上的最大点。无碰撞时取 $T$ 足够大使末截面值低于初始值。由 (8)、(9)、实增量支撑归纳和末端选择，最大点必满足 $t<T$、$b_i,b_j\in(0,R)$、$h$ 有限。

在该点 $\nabla_h U=0$，存在实数 $\lambda$ 使
$$
       \nabla_b(U+\epsilon\psi)=\lambda\nabla_b\phi_t(b),\qquad
                  L(U+\epsilon\psi)\le\lambda L\phi_t(b).
$$
第二式只在等相位曲线切向求二阶导数。因 $y_i(b)>0$，由隐函数可向右变动 $t$ 并保持约束，即使 $t=t_0$ 亦然。因此
$$
     \partial_t U-\lambda\partial_t\phi_t(b)\le\delta .
$$
而 (10)–(13) 给同一左边
$$
  d\cdot\nabla_b U-LU+\lambda L\phi_t(b)
          \ \ge\ \epsilon(L\psi-d\cdot\nabla_b\psi)
          \ \ge\ \epsilon ,
$$
矛盾。支撑归纳完成，从而站数归纳完成。

## 零坐标、极限和待办

给 $v$ 的各坐标加同一充分小的正数，仍在首根前，因为原整段的配分有正下界。先用连续性传 (1)、(2)，再按连续的相位提升传 (3)，保留其中严格的角条件。零图与单站包含在上述归纳中。

(1)、(4) 可在任意固定有限站表及有限实背景上按自由耗尽传递。沿实际方差归一切线，用非负磁窗实现 $v$，实窗实现 $h$，固定探测表可以有任意符号。若目标窗到强度一都在首根前，原格充分晚时也是如此，由复紧集上的特征函数及固定阶导数收敛。于是 (1)、(4) 在该切线成立。沿同一列全部正窗首根倒数的凸性也传递。此步用 [矩传递](../20261211-critical-magnetic-path/paper/field.tex) 和零点连续性。不同格距之间尚缺选择，C 待证。
