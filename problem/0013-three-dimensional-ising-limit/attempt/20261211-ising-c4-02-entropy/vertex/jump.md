# 普通范数的固定质量带

Lacia，ising-max-02。沿用[单团 (4)–(6)](cluster.md)（d1bd06d1）、[两侧截取 (1)–(3)](gate.md)、[真空波 (1)–(4)](face.md)的模型与候选前提。再用 t16w [负转移 (5)][negative]、[内段 (2)–(3)][interior]、[迹波稠密性][focus]（Git blob d1bd4aa55cda、4d801c8ce110、02ab32acfacb）。全篇固定一条实际切线。$h_X(q)=\sqrt{K_X(1/q)/q}$，$p$ 为内部位置概率，$G(f)=p(f)$。

## 结论

设开线段缺陷 $D_X$ 不恒零。给定任意一枚两点居中概率 $p_{r,w}$，左位置 $x_*=-rw$，右位置 $r(1-w)$，左权 $1-w$。取任意固定小的左位置邻域 $I_*$，$0<\lambda<\sqrt{w/(1-w)}$。存在一枚固定零自旋迹波 $v\in\mathcal V_\ell$、实光滑紧支窗 $g$、小横质心窗 $K$ 及常数 $C,c>0$，$\operatorname{supp}g-K\subset I_*$，使对每个充分大的 $q>0$ 有
$$
 \boxed{\quad
  \sup_{Y\in K}
   \big\|\mathbf1_{\lambda q\le M\le C q}
                 G(e^{iqx}g(Y+x))v\big\|
                          \ge c/h_X(q).
        \quad}                                                      \tag{1}
$$
可将上确界改成对 $K$ 的二次范数。也可在 (1) 直接用 $g\equiv1$，此时无需 $K$。右侧位置的版本交换两点，相应下端为 $\sqrt{(1-w)/w}$。$C$ 允许依赖固定几何。沿 $w\uparrow1$ 可指定**任意大**的固定质量下端，$v,c,C$ 可变。本页没有自旋截断。

## 在旁腿上去掉一侧核

设两个磁点横窗 $f,j$ 的支撑分别在 $I<J$，$K$ 在两者之间。外波取
$$
       \xi=i_1(Y)\gamma(b)v,\qquad
             \operatorname{supp}i_1\subset K,\quad
             \operatorname{supp}\gamma\subset (b_0,R).
$$
$i_1,\gamma$ 光滑紧支，$b_0>0$，$v$ 固定，有全部质量图。取小窗使
$$
   b_\xi\,\frac{z-Y_\xi}{z-y}\in (b_1,b_2)
      \quad(y\in I,\ z\in J,\ Y_\xi\in K,\
              b_\xi\in\operatorname{supp}\gamma),\qquad
      0<b_1<b_2<b_3<b_0 .                                          \tag{2}
$$
略放宽 $I,J,K$ 仍然如此。取 $g=1$ 于 $I$。以下的 $\Xi_f=\phi(f)\Omega$ 是裸磁波，$a$ 为纵坐标 $u$ 的动量。令 $A(b)$ 属于共同有界的一族标量函数。固定 $B\ge1$。则
$$
 \begin{split}
  \big\langle (C^\sigma_{L,B})^*\xi,\, b A(b)\Xi_f\big\rangle
     =\big\langle (\phi_{B}^\sigma(j))^*\xi,\,
                          \omega(b)b A(b)\Xi_f\big\rangle+o(1),
          \quad L\longrightarrow\infty ,\\
   \phi_B^\sigma(j)=W_\sigma(\operatorname{ad}_b/B)\phi(j).
 \end{split}                                                        \tag{3}
$$
$\omega\in C_c^\infty(0,b_3)$ 等于一于 $[b_1,b_2]$，$o(1)$ 对 $A$ 一致。右边只读第一槽的 $b<b_3$ 部分。证明不把 $a$ 与 $bY$ 作强对易。

先看中间动量 $b<b_3$。从 $\xi$ 作用磁场到该带是严格负的 $b$ 转移，可给 $\phi_B^\sigma(j)^*$ 插负紧带的光滑平台。取
$$
              \delta_+/2<p_0<(1-\beta)/2 ,
                    \qquad \delta_+=\beta-1/2 .
$$
[负转移 (5)][negative]给第一槽在 $\mathcal E_{p_0}$ 中。$W_{-\sigma}(\operatorname{ad}_a/L)$ 用一次范数有限的核取平移共轭，由强连续和 $\xi$ 的图收敛，去掉该窗在上述输出图中收敛。第二槽在此带的 $\mathcal E_{-p_0}$ 上盖一致，因单磁质量累积、$a=(n^2+k^2)/(2b)$ 及前乘 $b$。此时可用裸点 $z$ 的精确守恒 $b(Y-z)$，即[内段 (3)][interior]交换两点的版本，留下 (2) 的中间 $b$，故可插 $\omega$。

对于 $b\ge b_3$，保留 $L$。先去掉 $b>L^4$ 或 $M>L^4$。第一槽含两枚 Schwartz 乘子，任意 $E^s$ 图在该尾皆为 $O_{s,N,B}(L^{-N})$。例如以输入、输出的 $1+a,1+b$ 二幂段配对，若大输出动量与输入可比，取 $\xi$ 的任意阶图；否则在转移变量按大段的量级截取 $W$，逆变换一次范数有任意次 $(1+|\alpha|/L)^{-1}$ 或 $(1+|\gamma|/B)^{-1}$ 衰减。点型 (3) 的固定次费用可吸收，且 $E\gtrsim b+M$。第二槽有一致的 $\mathcal E_{-4}$ 上盖。这就控制了尾。

剩下只投影 $M\le L^4,\ b_3\le b\le L^4$，不截横频。把 $W_{-\sigma}(\operatorname{ad}_a/L)$ 写成平移共轭，用核变量 $t$，两边的外横窗均由 $e^{it k^2/(2bL)}$ 或反号演化。因两边 $b$ 均离零，可以把两只演化后的横窗截回稍大的 $I,K$，代价任意次快降。具体在横坐标的任一固定 Sobolev 图，用 Taylor 到 $N-1$ 阶，有限项全在原支撑，余项至多 $C_N(|t|/L)^N$；$M$ 部分是相应的内部酉。有限 $M,b$ 使点型所需图仅有与 $N$ 无关的固定次 $L$ 费用，$t$ 核为 Schwartz，$b$ 平移保持支撑。截回后由 (2) 的严格余量，$z$ 点两槽的 $b(Y-z)$ 谱分开，配对严格为零。此步对每个 $z$ 使用点型，最后按 $j$ 积分。因此 $b\ge b_3$ 的贡献趋零，证 (3)。

在 (3) 右侧作用 $\phi_B^\sigma(j)$ 时，$\gamma_{\rm tr}=b_\xi-b>0$，故两岸 $W_\sigma(\gamma_{\rm tr}/B)$ **相同**。令 $B\to\infty$ 可将其换成一，误差仍对 $A$ 一致；证明用负转移 (5) 配固定光滑平台，所乘频窗在该紧段以任意固定阶导数趋一。

## 合成低端读数

先使 $q\to\infty$，再取 $L\to\infty$，最后 $B\to\infty$。由两侧截取 (2)、真空波 (2) 及 (3) 有
$$
 \boxed{\quad
   \limsup_{B\to\infty}\limsup_{L\to\infty}\limsup_{q\to\infty}
    \left|
      \langle H_+\xi,T_q(m)\psi_{L,B}\rangle
       -\left\langle\phi(j)^*\xi,\
           \omega(b)b A_{X_q}(m;b)\Xi_f\right\rangle
    \right|=0 .
      \quad}                                                       \tag{4}
$$
仍按上述负带定义 $\phi(j)^*\xi$。$m$ 是任意正紧段内光滑函数。两枚半核的单磁系数可以直接相加，因为 (3) 去掉 $a$ 窗以后，两枚 $b$ 窗在所读的转移区间完全相同。$A_{X_q}$ 随 $q$ 变化，不需它有极限。

说明 (4) 的主项确可使之离零。在 $y,Y_\xi,z$ 靠近 $0,rw,r$，$b_\xi$ 靠近一的开片中，[单团 (4)–(6)](cluster.md)给非零裸双磁配对。取该稿非零子片。可以先用无内部截断的稳定偶窗 $J_\ell[H(eM)]$，因裸波仅读相应两点，且该截断在邻域为一。按[迹波稠密性][focus]在质量二阶图中换成固定 $v\in\mathcal V_\ell$，保留非零值及任意阶质量图。交换端点的[内段 (2)][interior]使这份配对正是
$$
            \langle\phi(j)^*\xi,\omega(b)\Xi_f\rangle .
$$
多乘一个 $b$ 后仍可选出非零的乘积测试。确实守恒把 $b$ 换成 (2) 左端，后者在开片上光滑非零，乘上后不会把非零分布变成零。这里的代换可由 $b(Y-z)$ 的群等式求导，$\Xi_f$ 中的 $Y$ 以 $y$ 读，$\xi$ 中的 $Y$ 仍按外窗变量读，再除以 $y-z$。所有操作可在共同负转移紧带内对 $y,z,Y_\xi,b_\xi$ 的光滑测试作张量展开，(5) 的图界保证连续，故无谱支撑上的法向导数遗漏。

最后在 (2) 中可选窗足够小，使 $b_0/b_2>1+\lambda^2$。在[真空波 (4)](face.md)取平台，令其支撑下端 $d$ 满足
$$
              (1+\lambda^2)/(2 b_0)<d<1/(2 b_2).
$$
取 $\omega$ 支在略放宽的 $[b_1,b_2]$，平台也覆盖对应区间。主项同换成 $A=1$ 的误差由两槽的 $\pm p_0$ 图控制，可一致小于非零值的四分之一。故可先选一对**固定**的 $B,L$，使 (4) 的首个配对对一切充分大的 $q$ 有共同严格正的模下盖。应用两侧截取 (3)，取 $\epsilon$ 足够小，得所需质量带，因 $2ab=M^2+k^2$。在 $H_+\xi$ 提出 $b e^{iqY}i_1(Y)\gamma(b)$ 再积分即为 (1)。此证明保留每个大频率、普通范数和真实磁二点归一。

[negative]: ../../20261211-conformal-locality/marginal/negative.md
[interior]: ../../20261211-conformal-locality/marginal/interior.md
[focus]: ../../20261211-conformal-locality/marginal/focus.md#未选择时的必要区间
