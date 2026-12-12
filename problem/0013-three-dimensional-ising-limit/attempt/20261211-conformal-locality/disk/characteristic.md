# 相邻磁层的外侧方程和两个特征频率

Lacia。沿用 [真实交的整数速度](../horizon/integer.md)、[相邻包含](../horizon/match.md)、[降阶一次式 (a)](../horizon/transport.md)以及 12 [降阶 (1)–(4)][ladder]的候选输入。先逐条实际切线，不需伸缩测度。取正质量翻号奇部分。$j\ge1$，在 $|S|\le j$ 内记
$$
  J=MS,\quad H_+=\{|S|\le j\},\quad H_-=\{|S|<j\},
   \qquad I:H_-\hookrightarrow H_+,\qquad
   R_+=R_j,\quad R_-=R_{j-1}.
$$
$P_{s,\pm}=\mathbf1_{R_\pm\le s}$，$A_s=P_{s,+}-I P_{s,-} I^*$。两个长度截断均为真交投影。下文 $D=M\sqrt{1-S^2/j^2}$ 限在 $H_-$，$d_-=T_{j-1}-X_{j-1}^2/j^2$。$x\in P_{r,+}H_+$，$u=I^*x$。若 $x\in A_rH_+$，则 $P_{r,-}u=0$。

## 外侧的齐次方程

对实光滑紧窗 $f$ 支在 $(r,\infty)$，
$$
 \boxed{\quad
    f(R_-)u\in\operatorname{Dom}D,\qquad
    \|D f(R_-)u\|^2=\|\sqrt{d_-} f'(R_-)u\|^2 .
 \quad}                                                            \tag{1}
$$
而且对于任意 $v\in\operatorname{Dom}M^2\cap H_-$ 支在 $R_-\ge r+\epsilon$，$\epsilon>0$，有 $\langle D^2 v,u\rangle=0$。不要求 $u$ 整体有一阶质量图。

先以实偶光滑概率窗的余弦变换 $\chi(hM)$ 磨光 $x$，窗支在 $[-1,1]$。$x_h$ 支在 $R_+\le r+h$，且
$D^2 I^* x_h\in P_{r+h,-}H_-$。后式用 [12 降阶 (2)][ladder]。因此 $h<\epsilon$ 时可移槽证明配对式，再取极限。由整数速度二次型相减，令 $u_h=I^*x_h$，
$$
  \|D f(R_-)u_h\|^2
    =\Re\langle D^2u_h,f(R_-)^2u_h\rangle+
                  \|\sqrt{d_-} f'(R_-)u_h\|^2 .
$$
首项在 $h$ 小时为零。对两份 $h$ 的差同理，$D$ 闭性即给 (1)。

还有向量式。用[降阶一次式 (a)](../horizon/transport.md)的等距 $\mathcal U$、速度匹配 $W$ 及 $C=\sqrt{d_+}-W\sqrt{d_-}I^*$，有
$$
 \boxed{\qquad
    D f(R_-)u=-\mathcal U W\sqrt{d_-}\, f'(R_-)u .
       \qquad}                                                     \tag{2}
$$
因为 $f(R_+)x=f'(R_+)x=0$，右边等于 $\mathcal U f'(R_+)Cx$。特别 $f'(R_+)Cx$ 在 $\mathcal U$ 的初空间内。对外侧相同支撑的两份复窗及两份输入，(2) 给 (1) 的复极化。可用有界光滑逼近扩至紧支 Lipschitz 窗，窗在 $r$ 内为零且在 $r$ 连续。导数在 $d_-$ 加权的谱上读取，该测度绝对连续，见 12 [长度纤维 (1)][fiber]。

## 两个特征频率

取实偶光滑紧支概率窗的 Fourier 变换 $\varphi$，要求原窗支在 $[-1/2,1/2]$ 且 $0\le\varphi\le1$。可取支在 $[-1/4,1/4]$ 的光滑偶概率窗的自卷积。$t>0$，在全层定义
$$
 \begin{aligned}
    K_t &=1-\big(1-\varphi(t(M+J/j))\big)
              \big(1-\varphi(t(M-J/j))\big),\\
    d(M,S)&=M(1-|S|/j).
 \end{aligned}
$$
则 $0\le K_t\le1$，并有
$$
 \boxed{\begin{aligned}
     (1-K_t)x &\in I P_{r+t,-}H_- ,
          &\qquad \mathfrak c_X((1-K_t)x)&=0,\\
     (1-P_{r+t,-})u&=(1-P_{r+t,-})K_t u ,
          &\qquad K_t &\le C_N(1+t\,d(M,S))^{-N}
                               \qquad(N\ge1).
 \end{aligned}}                                                    \tag{3}
$$
核在最高两行等于一。这里用 $I$ 识别低带上的演算。

事实上，单项的和是 $2\int\cos(stM)\cos(stJ/j)\,\check\varphi(s)\,ds$，其中 $\check\varphi$ 是上述概率窗。乘积可写成
$$
    \iint \cos((s+s')tM)e^{i(s-s')tJ/j}
                     \check\varphi(s)\check\varphi(s')\,ds\,ds'.
$$
这是将 $(s,s')$ 改成 $(-s',-s)$ 后取平均。单项的和与乘积从 $R_+$ 支撑向外传播至多 $t$，乘积用
$|s+s'|+|s-s'|=2\max(|s|,|s'|)\le1$。$1-K_t$ 在最高两行严格为零，故同一输出已在所称的低层真交中。低质量系数为零由 $1-K_t=O((tM)^4)$ 及 [12 降阶 (1)][ladder]。其余各式由谱演算及快降直接得出。

相应的外侧质量预算为
$$
 \boxed{\begin{aligned}
   \|(1-P_{r+t,-})u\|
       &\le C_N\|(1+t\,d(M,S))^{-N} u\|,\\
   \|(R_--r)_+^\gamma u\|
       &\le C_\gamma \|d(M,S)^{-\gamma}u\|
                                   &&(\gamma>0).
 \end{aligned}}                                                     \tag{4}
$$
第二式在第一式平方后以 $2\gamma t^{2\gamma-1}dt$ 积分，取 $N>\gamma$。两式与自旋上限无关，右边允许无穷。特别取 $0<q<1$，可用
$$
  \|\mathbf1_{\{|S|\le qj,\ M\le A/t\}}u\|
     +\|\mathbf1_{\{|S|>qj\}}u\|+ C_N(1+(1-q)A)^{-N}\|u\|
$$
上盖第一式左端。旧层自身最上两行的频率仅为 $M/j$，不能统一以 $M$ 替换 $d(M,S)$。

还有一份单向正性。如果 $x\in A_r H_+$，则
$$
     \|(1-K_t)^{1/2}x\|^2
              \le\|(P_{r+t,-}-P_{r,-})u\|^2 .                      \tag{5}
$$
在左边的内积 $\langle x,(1-K_t)x\rangle$ 中把第一槽投到 $I P_{r+t,-}$，再用 $P_{r,-}u=0$ 和收缩性。

## 外侧的波方程

记 $Q_L=1-P_{L,-}$，$L>r$。若 $|t|+j|s|<L-r$，则
$$
 \boxed{\quad
   Q_L\cos(tM)e^{isJ}u
      =\tfrac12 Q_L\big(e^{i(s+t/j)J}+e^{i(s-t/j)J}\big)u.
 \quad}                                                            \tag{6}
$$
同 (3)，两侧移到一边作用于 $x$ 时最高两行消去，且支撑仍在 $R_+<L$。右侧关于 $s\pm t/j$ 的两个函数在 $j|\cdot|<L-r$ 各为次数至多 $2j-2$ 的向量多项式。证明在分布意义下令 $G(t,s)$ 为左边。由 (6)，$(\partial_s^2-j^2\partial_t^2)G=0$。在 $H_-$ 的联合谱上还有
$$
        \partial_s\prod_{\ell=1}^{j-1}
              (\partial_s^2-\ell^2\partial_t^2)G=0 .
$$
前式代入后，后式变成非零常数乘 $\partial_s^{2j-1}G=0$。固定 $t=0$ 可用连续性和内紧窗逼近，得结论。特别外侧投影后存在上述多项式的全部强导数，并不由此把 $u$ 放在全局的质量高阶图。

**尚缺。** 在 $x=z_{r,j}-z_{r,j-1}$ 上，(4) 的右边仍可受最低质量和最上几行支配。单独取正的高阶逆幂无法得到磁系数的逐层求和。下一步需利用 (1)–(3) 在多层间的相容性或另排这两种集中。

[ladder]: ../../20261212-ising-12-scale-flow/cone/ladder.md
[fiber]: ../../20261212-ising-12-scale-flow/fiber.md
