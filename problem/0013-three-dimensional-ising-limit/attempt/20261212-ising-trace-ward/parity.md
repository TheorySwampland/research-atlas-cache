# 只看穿面奇偶记录的相邻交换

Lacia，`ising-trace`。从[半盒子式 (3)–(4)](bias.md)出发，给出二维平面上一个有界的相邻交换读数。精确式先取任意关于第三轴半格镜 $x_3=1/2$ 对称的有限自由盒，最近邻均匀正键 $\beta$。到[径向总和 (1)](sum.md)才专用精确临界无限自由态与相应候选输入。

## 平面的概率和读数

$t=\tanh\beta$。沿穿镜键展开 $e^{\beta\sigma_+\sigma_-}=\cosh\beta(1+t\sigma_+\sigma_-)$。取 $S$ 为穿镜奇集，以平面站编号。记 $Z(S)$ 为一侧自由半盒自旋积期望，则
$$
       \pi(S)=\frac{t^{|S|} Z(S)^2}{\sum_R t^{|R|} Z(R)^2}.
$$
只取偶集，每份有正权。对有向平面最近邻边 $e=(a,b)$，
$$
   \alpha_e=S_a-S_b,\qquad
   R_e=\frac{Z(S\triangle\{a,b\})}{Z(S)},\qquad
   I_e=\alpha_e R_e ,
$$
其中 $S_a=\mathbf1_{a\in S}$。若 $S^e$ 交换两端的零一值，则在全部记录上
$$
      \boxed{\qquad I_e=\alpha_e
                    \sqrt{\frac{\pi(S^e)}{\pi(S)}} ,\qquad
             |I_e|\le 1/t,\qquad E_\pi I_e=0 .\qquad}             \tag{1}
$$
当两值不同，高温展开中沿该边切换奇偶，权比在 $[t,1/t]$。两值相同两式皆为零。零均值由对合。因此这是只需穿面记录**自身分布**的比，不需配分函数绝对值。它对任一交换不变的函数正交，尤其对不读端点的函数。它本身允许读整个平面。

令 $F_e=\sigma_{a,0}\sigma_{b,1}-\sigma_{b,0}\sigma_{a,1}$。对端点互不相交的 $e,f$ 有
$$
 \boxed{\qquad
           E_\pi[I_e I_f]=-\frac{t^2}{(1-t^2)^2} E[F_e F_f].
 \qquad}                                                           \tag{2}
$$
核对方向。写 $f=(c,d)$，固定两边以外 $R$。两端各占一站的四项中，$S=Rac,Rbd$ 贡献正的 $Z(Rad)Z(Rbc)$，另两项给负的 $Z(Rac)Z(Rbd)$。总和为 $-2t^2$ 乘[半盒式 (3)](bias.md)的子式，再除同一分母。该式也可对任意不交端点直接按穿镜键展开，不要求 $e,f$ 平行。

条件于 $S$，在一侧抽乘积 Poisson 权并以奇集为 $S$ 限制的无符号电流，$N_e$ 是半盒平面边的重数。另有
$$
    E_\pi[I_e I_f]=-\frac{1}{2\beta^2}
              E_\pi\left[\alpha_e\alpha_f
                          \operatorname{Cov}(N_e,N_f\mid S)\right].
                                                                    \tag{3}
$$
确实边重协方差除以 $\beta^2$ 为 $Z(S\triangle e\triangle f)/Z(S)-R_eR_f$，此处 $e,f$ 也表两端站集。第一项乘 $\alpha_e\alpha_f$ 后对 $S$ 求和，改变量 $S\mapsto S^e$ 即为 $-E I_e I_f$，证得 (3)。两式都只在不交边使用。条件协方差矩阵的正定性不能直接给非对角带权和的符号。

## 同一无穷平面的定义

为每一穿镜键设置一个零一位。对有限边集的任一奇偶模式的边际，直接用原来穿镜展开定义；可以等价地从通常随机电流的整份奇集为空的权取边重奇偶。为避免把有号展开误读成给定自旋后的概率，明确约定**只用后者或直接用边际公式**。直接公式是在每条指定边的原 Gibbs 期望内乘
$$
       \frac{(t\sigma_{a,0}\sigma_{a,1})^{S_a}}
                       {1+t\sigma_{a,0}\sigma_{a,1}} ,
$$
然后对所有指定边求积取期望。该函数可以为负；期望非负由有限盒的正展开保证，各模式概率互相相容。于是有平稳无限记录 $\pi$，其所有有限边际由原自由态唯一确定。

对固定相邻交换，有限盒的 $\pi$ 与其交换像的密度比在 $[t^2,t^{-2}]$，故无限律下也有此界。现在对 $S_a\ne S_b$ 置 $I_e=\alpha_e\sqrt{d(\pi\circ e)/d\pi}$，其余置零。还需核实 (2)，不能由弱收敛直接传平方根比。
现在用[中间面亲合度 (2)–(3)](affinity.md)消去这份缺口。以下固定精确临界。给定偶数有限集 $A$，记 $\Lambda$ 为对称有限盒，$D$ 是包含 $A$ 的固定平面盘。写
$$
 r_\Lambda^A=\sqrt{d\pi_\Lambda^A/d\pi_\Lambda},
 \qquad h_{\Lambda,D}^A=\sqrt{d\pi_{\Lambda,D}^A/d\pi_{\Lambda,D}} .
$$
上标指翻动整组位。二者由配路有共同上盖 $C_A$。条件于 $D$，$(r_\Lambda^A)^2$ 的均值是 $(h_{\Lambda,D}^A)^2$，故 $r_\Lambda^A$ 的条件均值不超过 $h_{\Lambda,D}^A$。由此
$$
 \begin{aligned}
  E_{\pi_\Lambda}(r_\Lambda^A-h_{\Lambda,D}^A)^2
   &= 2 E_{\pi_\Lambda} h_{\Lambda,D}^A(h_{\Lambda,D}^A-r_\Lambda^A)\\
   &\le 2 C_A
     \left[\mathfrak a(\pi_{\Lambda,D},\pi_{\Lambda,D}^A)
                                      - E_{\mu_\Lambda}\tau_A\right].
 \end{aligned}                                                       \tag{4}
$$
无限律同样成立。右侧先送大盒，再取 $D=D_R$ 扩大，为 $O_A(R^{-\kappa})$。固定盘上有限维边际比可传极限，零概率项用一致上盖。故 $r_\Lambda^A$ 连同任意固定有界柱函数按所有有限阶矩传到同一无限律的 $r^A$。取 $A=\{a,b\}$，$I_e=\alpha_e r^A$，因两位相异时翻动和交换相同。得 (1)–(2) 在该**真正无限记录**上成立。(3) 的无穷条件化另见[平面对偶](dual.md)。

## 零频四阶余项

现在只在 $\pi$ 上置
$$
  J(y)=\sum_{i=1}^2 E_\pi[I_{(0,e_i)}I_{(y,y+e_i)}],\qquad
  \widehat J(p)=\sum_{y\in\mathbb Z^2}\cos(p\cdot y) J(y),
  \qquad c_t=\frac{t^2}{(1-t^2)^2}.
$$
此处 $J$ 是协方差核，和[求和稿](sum.md)的键差另记。由 (2)，$|y|\ge2$ 时 $J(y)=-c_t G(y)=O(|y|^{-6})$。故 $\widehat J\ge0$，有连续二阶导数。由[求和 (1)](sum.md)有
$$
      \sum_{M\le |y|<N}|y|^4 J(y)
              =\frac{2\pi l_F^2 c_t}{3}\mathcal S(M,N)+O(1).         \tag{5}
$$
对固定充分大 $M$，当 $p\to0$，**方向任意**，有
$$
 \boxed{\quad
  \frac{\widehat J(p)-\widehat J(0)-p^{\mathsf T}\nabla^2\widehat J(0)p/2}
       {|p|^4}
   =\frac{\pi l_F^2 c_t}{96}\mathcal S(M,\lfloor |p|^{-1}\rfloor)+O_M(1).
 \quad}                                                             \tag{6}
$$
确实在 $|y|<|p|^{-1}$ 展开，六阶余项除以 $|p|^4$ 后总共 $O(1)$，外部用常数和二次项亦然。内区四次项由[求和 (3)–(5)](sum.md)取径向主部换成极坐标积分，带四次权的余幂绝对可和，格胞误差也可和。方向四次幂均值为 $3/8$，再乘 $1/24$ 得 $1/64$。代入 (5) 即得。

因此只要沿任一列非零 $p\to0$ 左端**有上盖**，就有 $\mathcal S(M,\infty)<\infty$，从而原格六次小量，再按[求和稿末节](sum.md)所列候选给 C。反向在该处速度候选下 C 亦给双向有界。若 C 失败，在这些候选下左端趋于正无穷，至多对数。正定性及 (1) 的单边有界还不足以给出所需的上盖。
