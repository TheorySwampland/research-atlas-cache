# 二位置角调制的质量因子与自旋平方

Lacia，`ising-02`。采用[角调制稿](modulation.md)的三维临界 Ising 模型及候选上游，仍在伸缩不变概率的增广网上取有限剪切谱，只在 $d\ne0$ 的角谱几乎处处恰有二位置的分支。本页**不取** $c=Ta$，不要求高阶角字词、轨道光滑性或整份 $J$ 图。记 $x=\lambda>0,\ M=\mathsf M,\ H=M^2,\ J=MS$，$S$ 为静止自旋。

取 $h\in C_c^\infty(I)$ 实，$I\Subset(0,\pi)$，$h d\ne0$，定义
$$
     a=\frac{h d}{\|h d\|},\qquad
      c=\frac{h(d+u_\psi)}{\|h d\|},\qquad
      \gamma=\|c\|^2 .
$$
这里 $\theta=2\arcsin\sqrt w$，$\psi=\theta$ 于 $I$ 邻域，$u_\psi$ 来自 08 [调和转移 (1)–(2)](../../20261211-ising-c4-08-even-spectrum/crest/transfer.md#结论)。保留 $c$ 相对 $a$ 的奇异分量。以下 $f,g$ 为正长度光滑紧支函数，允许复值。令 $\mathcal X=L^2((0,\infty),dx)$，
$$
   I_n f=e^{in\theta} f a,\qquad C_n f=e^{in\theta} f c,\qquad
              L_j f=f'+j f/x,\qquad n\in\mathbb Z .
$$

## 结果

在整个 $\mathcal X$ 上有等距映射 $B_n$ 和有界映射 $D_n$，满足
$$
 \boxed{\begin{gathered}
        M I_n f=B_n L_1 f,\qquad
          M C_n g=-B_n(g/x)+D_n L_2g,\\
          B_n^*D_n=0,\qquad D_n^*D_n=\gamma I .
 \end{gathered}}                                                    \tag{1}
$$
令 $Q g=x^{-2}\int_0^x y g(y)dy$。则对 $g=L_1 f$，在普通物理空间有
$$
 \boxed{\quad
     \left\|\frac{S}{n}\mathbf1_{M\le\sqrt n}B_n g
                   -i\big(I_n(1-Q)g+C_n Qg\big)\right\|
                                   \longrightarrow0 .              \quad} \tag{2}
$$
这里 $n\to+\infty$。特别用酉 Mellin 变换
$\widehat g(\xi)=(2\pi)^{-1/2}\int_0^\infty x^{-1/2-i\xi}g(x)dx$ 得
$$
 \boxed{\quad
        \lim_{n\to\infty}\Big\|\frac{S}{n}\mathbf1_{M\le\sqrt n}B_n g\Big\|^2
          =\int_{\mathbb R}
                   \frac{\xi^2+1/4+\gamma}{\xi^2+9/4}
                                      |\widehat g(\xi)|^2d\xi .
       \quad}                                                       \tag{3}
$$
若另有 $J(fa)$ 是普通向量对每个 $f$ 成立，则 (2)–(3) 可以去掉质量窗，并且适用于全部 $g\in\mathcal X$。这条附加条件例如由 08 [角调制 (5)](../../20261211-ising-c4-08-even-spectrum/crest/rank.md#角调制)的图条件提供。

## 两份角方程的平方

置 $d_1=c-a$，按 08 调和转移有
$$
 \begin{gathered}
      (A-9/4+3T)a=0,\qquad
          (A-25/4+5T)d_1=0,\qquad
         \langle a,c\rangle=0,\qquad
                       \langle T a,c\rangle=\tfrac12 .
 \end{gathered}
$$
最后一式按角型反对偶读取，因而 $\gamma>0$。角窗可同时乘到两列，因角梯度在二位置上为零，见 02 [角型引理](../seam/connection.md#一个角型引理)。因此同样的配对也适用于两列同乘 $e^{in\theta}$。压缩 $A$ 得
$$
                 A[a]=9/4,\qquad
          A(a,c)=-3/2,\qquad A[c]=1+25\gamma/4 .
$$
在正长度用 08 [径向联络型 (1)–(2)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md#结论)及实斜对称性作分部，得
$$
             \|M(I_n f+C_n g)\|^2
                  =\|L_1 f-g/x\|^2+\gamma\|L_2 g\|^2 .
                                                                    \tag{4}
$$
具体交叉项来自
$H(f a)=(-f''+2f/x^2)a-2(f'/x+f/x^2)T a$
的型式。$g$ 的对角项是 $\gamma\|g'\|^2+(1+6\gamma)\|g/x\|^2$。式 (4) 保留两列的全部质量能量。

$L_j$ 在紧支光滑测试上的像于 $\mathcal X$ 稠密，因正交补解 $-v'+jv/x=0$，而 $x^j$ 在大端不可积平方。由 (4) 先取 $B_n$，再把 $M C_n g+B_n(g/x)$ 配 $B_n L_1 f$，得其与 $B_n$ 像正交。范数平方为 $\gamma\|L_2g\|^2$，故得 $D_n$ 和 (1)。另有
$$
      Z_{n,f}=I_n f'+C_n(f/x),\qquad
             M Z_{n,f}=B_n(L_1f)'+D_n(L_1 f/x).                     \tag{5}
$$
特别 $Z_{n,f}$ 的质量图范数对 $n$ 一致。

## 从反向转动改用静止自旋

由[角调制稿 (8)](modulation.md#第二槽只用图对偶)在固定径向窗上的公式，
$$
                J I_n f=e^{in\Theta}J I_0 f+in Z_{n,f}
                                         \quad\text{于 }\mathcal V^*,
$$
其中 $\mathcal V=\operatorname{Dom}M$，$\Theta$ 在所用盒恢复 $\theta$。按该稿 (3) 及其后说明，或 06 [角振荡图界 (6)–(7)](../../20261211-c4-06-exterior-response/invariant/angular.md#角振荡的图界)，
$$
              \|e^{in\Theta}J I_0 f\|_{\mathcal V^*}=o(\sqrt n).
$$
这里将该相位乘上 $\chi(nR)$ 不改变对偶向量，因在 $I_0 f$ 所见的完整读数邻域该截断等于一。$\mathbf1_{M\le\sqrt n}$ 从 $\mathcal V^*$ 到普通空间的范数至多 $\sqrt{1+n}$。由 (5) 还可去掉 $Z_{n,f}$ 上相同的窗。因此
$$
             \left\|\mathbf1_{M\le\sqrt n} S B_n L_1 f/n
                                  -i Z_{n,f}\right\|\to0 .
$$
左端第一项按共同谱截断得到，因为 $B_n L_1 f=M I_n f$。$Q L_1 f=f/x$ 由积分即得，故有 (2)。

两槽普通内积中 $a\perp c$，所以 (2) 右向量的平方为
$\|(1-Q)g\|^2+\gamma\|Qg\|^2$。对数坐标换元使 $Q$ 成为乘子 $(3/2+i\xi)^{-1}$，给 (3)。该极限是**质量截断后的二次矩**，没有由此单独给出未截断的联合谱弱极限。

## 普通图版本

若每枚 $J I_0 f$ 均普通，由 08 [转动局部性 (3)](../../20261211-ising-c4-08-even-spectrum/crest/transfer.md#转动的局部性)只见所用二位置紧盒。上节的转动差式因此为普通向量等式。还须核对延至任意 $g$ 的一致性。存在两枚固定角向量 $v_0,v_1$ 使
$$
                        J(f a)=f' v_1+ f v_0/x .                    \tag{6}
$$
确实在任一正紧带上先取紧支光滑延拓 $f_0,f_1$，在带内分别为 $1,x$。在该带上 $f$ 的链式法则给
$$
                  J(f a)=f J(f_0 a)+
                              f'\big(J(f_1 a)-x J(f_0 a)\big).
$$
用局部光滑读数恢复真长度，并在带的内部使用 07 乘子链在 $Z$ 上的[零参数版](../../20261211-ising-c4-08-even-spectrum/rotation/radius.md#乘子极化)。二次项为零因为 $\mathcal B(x,x)=0$ 在二位置上。由转动局部性这些内部代表相容，在需要分离读数邻域时可用[双平顶恢复](../pencil/ladder.md#短时间平滑不改变指定盒)。再以 $U_s f(x)=s^{-1/2}f(x/s),\ JU_s=s^{-1}U_sJ$ 得两系数齐次，$x J(f_0 a)$ 及 $J(f_1 a)-xJ(f_0 a)$ 分别沿长度恒定。先在对数坐标作局部卷积即可将齐次性化为恒定性，得 (6)。

由 $\|L_1 f\|^2=\|f'\|^2+2\|f/x\|^2$，(6) 给 $\|J I_0 f\|\le C\|L_1 f\|$。于是 $S B_0$ 由 $S$ 的闭性在整个 $\mathcal X$ 有界。对 $g=L_1 f$，转动差式成为
$$
       S B_n g=e^{in\theta}S B_0 g+
                         in\big(I_n(1-Q)g+C_n Qg\big).
$$
$Q$ 有界，再由 $S$ 闭性将等式传到全部 $g$，即得去窗的 (2)–(3)。这里仍未假设 $T a$ 有普通代表或 $c=Ta$。

## 在根号频率处去掉普通质量尾

以下重新只用开头的假设。对任意 $\epsilon>0,\ g\in\mathcal X$，
$$
 \boxed{\quad
   \|\mathbf1_{M>\epsilon\sqrt n} B_n g\|\longrightarrow0,\qquad
   \lim_{\eta\downarrow0}\sup_n\|\mathbf1_{M<\eta} B_n g\|=0,\qquad
   \lim_{L\to\infty}\limsup_n
                 \|\mathbf1_{|S|>Ln}B_n g\|=0 .
       \quad}                                                       \tag{7}
$$
第一式的截断只对普通范数，不能用来从 (2) 中去掉带自旋的截断。

先取 $g=L_1 f$。置 $v=f a$，$z_n=e^{in\Theta}v$。$\Theta$ 在所用二位置盒上的质量梯度为零，故由[角型引理的质量版](word.md#差式与波动方程的交换)有
$$
        H z_n=e^{in\Theta}Hv=e^{in\Theta}\chi(nR)Hv
                                             \qquad\text{于 }\mathcal V^* .
$$
第二式因为 $R=0$ 于该盒，$\chi(nR)$ 在完整读数邻域恒一，质量型在读数分离的支撑间为零。也可用 $\Gamma_R v=0$ 及 $\chi(nR)v=v$ 直接得到。若 $y_n$ 仅见 $M>\epsilon\sqrt n$ 且 $\|M y_n\|\le1$，则 $\|y_n\|\le1/(\epsilon\sqrt n)$。由[角调制稿 (3)](modulation.md#在角导数小的区域调制)，$e^{-in\Theta}\chi(nR)y_n$ 在 $\mathcal V$ 有界而普通趋零，故配固定 $Hv$ 趋零。对所有这类 $y_n$ 取上确界，给第一式。第二式由 (1) 直接得 $\|\mathbf1_{M<\eta}B_n L_1 f\|\le\eta\|f\|$。第三式在 $M\le\sqrt n$ 用 (3) 的二次矩，在余部用第一式。最后由等距性和 $L_1$ 的稠密像扩至整个 $\mathcal X$。

因此这族向量的联合谱在 $(M/\sqrt n,J/n^{3/2})$ 上集中于零点。对 $I_n f$ 本身，由 (1) 和转动差式，也有 $M/\sqrt n,J/n^{3/2}$ 联合集中于零。确实 $M$ 的普通二次矩一致有界，在 $M\le\sqrt n$ 上 $J/n$ 作用后的普通范数亦一致有界。与[两个位置块 (1)](split.md#结果)合看，另乘 $e^{i\sqrt n x}$ 的 $I_n f$ 则在同一对坐标上集中于 $(1,-1)$。
