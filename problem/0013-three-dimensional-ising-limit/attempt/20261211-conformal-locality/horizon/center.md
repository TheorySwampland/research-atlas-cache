# 质心附近的单位置概率在两个倍率上的乘积

用 02 [全倍率系数 (1)–(3)][coeff]、07 [固定虚度 (1)][ratio]及 t16x [窄磁波 (4)–(7)][narrow]的候选前提。只须其中横频在 $[1/4,1/2]$ 及固定分母的估计，故虚度平方比大于一即可。与 t16x [短长度对数下界][log]相较，本页用一次抽样的位置 $x$ 测质心附近的质量。它比要求实际长度 $\Lambda$ 小涵盖更大事件。两槽都使用固定磁形状，保留滑动幂的原始比值。

## 乘积

在任意非空紧伸缩不变集 $\mathcal K$ 上，假设全部余弦磁系数满足
$$
             c_j(X)=1\quad(X\in\mathcal K,\ j\ge1).                 \tag{A}
$$
令 $q\to\infty$，取充分小的固定 $c_0>0$，置 $n=\lfloor c_0\log q\rfloor$、$s=q/n$、$Y=X^{[s]}$。写
$$
 \begin{gathered}
     n_X(q)=K_X(1/q)/q=m_X(q)^2,\qquad
     f(m)=(\sin m/m)^2,\qquad U_X=J_X f,\\
     b_X(q;u)=n_X(q)\,
                      \langle u,\mu_X((1+q^2x^2)^{-1})u\rangle,
                \qquad b_X(q)=b_X(q;U_X).
 \end{gathered}
$$
那么存在共同的 $c>0$，
$$
 \boxed{\quad
      b_X(q)\big(1+b_Y(n)\big)
                       \ge c\, n_Y(n)^2
                       \ge c' n^{4\delta_-}.
      \quad}                                                        \tag{1}
$$
其中 $\delta_-=\alpha-1/2$。第一个因子可换成 $b_X(q;u)$，只要 $\|(1+M)^\sigma u\|$ 有共同上盖，$|\langle u,\Phi_X\rangle|$ 有共同正下界，$\sigma>\delta_+$，常数根据这三项调节。还可在第一个因子的期望中加入长度事件 $\Lambda\le C_0 n/q$，$C_0$ 充分大。

特别，
$$
 \boxed{\quad
    \limsup_{q\to\infty}\ \sup_{X\in\mathcal K}
        \frac{b_X(q)\,(\log\log q)^{4\delta_-}}
             {(\log q)^{4\delta_-}}>0 .
       \quad}                                                       \tag{2}
$$
因此一份对该族一致的任意严格小于 $4\delta_-$ 次对数上盖足以排除 (A)。若 $\mathcal K$ 是有非零线段缺陷之切线的短距聚点集，由[红外检验的线段一节][residue]即可接该稿的同号异点下界。这本身没有给其所需的反向估计。

## 两份固定形状

取 $\delta_+<\sigma<2-\delta_+$。在允许更高图上盖的输入可直接降低 $\sigma$。$U_X$ 有此图上盖，由磁谱分带和 $|f(m)|\le\min(1,m^{-2})$。其与 $\Phi_X=J_X 1$ 的配对为 $\int f\,d\rho_X$，由[磁谱累计 (4)](confined.md#长度截断)在 $m\le1$ 有统一正下界。

选实非负光滑 $\chi$ 支在 $(1/4,1/2)$、积分一。记
$$
 \begin{aligned}
     G_q&=\mu_X\left(\int\chi(a)\cos(aqx)\,da\right),\\
     Z&=J_X[f_n(m/q)],\qquad
              f_n(v)=\frac{\sin^2(n\arctan v)}{n^2v^2}.
 \end{aligned}
$$
取 $c_0$ 充分小。按[窄磁波 (5)–(7)][narrow]，有某个 $\epsilon>0$ 使
$$
 \|(1+M)^{-\sigma}(G_q Z-\Phi_X)\|
         +\|\mathbf1_{\Lambda>C_0 n/q} Z\|\le C q^{-\epsilon}.
                                                                    \tag{3}
$$
具体地，先在 $X^{[q]}$ 上用该稿 (5) 的 $m$ 输入换成 $m/q$，输出到原单位 $L\le q$ 的费用为 $C C_1^n m_X(L)(L/q)^\eta$，固定 $\eta>0$ 可缩到 $\sigma-\delta_+$ 以下。按质量二幂相加即得第一项的低带。高带用 $\|Z\|\le C m_X(q)$ 和磁谱累计。长度尾在该稿 (6) 取 $R=C_0n$，先固定 $c_0$ 后把 $C_0$ 取大，足够支付 $m_X(q)$。从 (3) 得到
$$
        c\le\big|\langle u,\mathbf1_{\Lambda\le C_0 n/q}
                                                   G_q Z\rangle\big|.
$$

对位置测度用 Cauchy。因 $\chi$ 光滑，$|G_q|\le C\mu_X((1+q^2x^2)^{-1})$。将第二槽搬到 $Y$，它变为 $m_X(s)J_Y[f_n(m/n)]$，位置窗变成 $(1+n^2x^2)^{-1}$。记 $f^{[n]}(m)=f_n(m/n)$，得到
$$
              c\le C \frac{\sqrt{b_X(q;u)}}{m_X(q)}
                   \frac{m_X(s)}{m_Y(n)}
                      \sqrt{b_Y(n;J_Y f^{[n]})}.
                                                                    \tag{4}
$$
长度投影可全留在第一槽。由 $|m-n\arctan(m/n)|\le C m^3/n^2$，
$$
         |f^{[n]}(m)-f(m)|\le C\min(m/n^2,m^{-2}) .
$$
在 $m=n^{2/3}$ 分开，按磁谱上盖得
$$
       \|J_Y(f^{[n]}-f)\|\le C n^{-(4-2\delta_+)/3}.
$$
该指数严格大于一。故 (4) 中最后的平方根至多 $\sqrt{b_Y(n)}+C$，无需控制任意短长度锐投影的图范数。再用 $m_X(q)=m_X(s)m_Y(n)$ 证得 (1)。

## 保留临界对数

若 (2) 不成立，则一致地
$$
       b_X(q)=o\big((\log q/\log\log q)^{4\delta_-}\big),
       \qquad b_Y(n)=O\big((\log n)^{4\delta_-}\big).
$$
乘积是 $o(n^{4\delta_-})$，与 (1) 矛盾。即便上确界只读 $X$ 变化的高带，第二因子仍在同一族内，故两项可以同时使用。若 $\sup_X b_X(q)$ 已知至多任意固定对数幂，(1) 也给每条切线上第一因子至少 $c(\log q)^{4\delta_-}/(1+\log\log q)^C$ 的一致下界。

另在不作对数上盖时，$b_Y(n)=o(n_Y(n))$ 对 $Y$ 一致。确实沿任何收敛子列，固定 $f$ 可用一致质量截尾的单磁测试作强收敛，故 02 [位置强连续性 (1)][operator]给其单位置测度弱收敛。极限在零点无原子，由 06 [位置零集 (2)][atom]及[零长度排除](../midpoint/exclude.md)。先截离固定零邻域再缩小即可得一致小量。因此 $b_X(q;u)/n_Y(n)\to\infty$，仍可在第一个因子加上述长度事件。这一较弱推论同 t16x [质心窗 (1)][narrow]的 $p=1$ 相容。

## 固定任意横频后再放大

另取 07 [全正虚度比 (1)–(2)][sector]。对 (A) 保持不变。则 (2) 中的上极限为 $+\infty$。此外，取任意固定实 $\chi\in C_c^\infty(1,2)$、$\int\chi=1$，写 $\psi(x)=\int\chi(a)\cos(ax)da$。对 (1) 允许的全部 $X,u$ 一致有
$$
        \boxed{\quad
          \frac{n_X(q)}{(\log q)^{2\delta_-}}
                     \|\mu_X(\psi(qx))u\|^2
                      \longrightarrow+\infty .
          \quad}                                                     \tag{5}
$$
这里先取概率读数再取范数平方，故也是同一份概率上抽样两次的界。对每个固定 $k>0$ 可以用 $(1+|x|)^{-k}$ 代 $\psi(x)$。这是对 t16v [固定横窗 (1)、(3)][centroid]的增长率加强。该稿只须固定正实虚度，下面还使用全正实轴可取共同余幂。

确实，每次固定 $Q\ge1$，把 (3) 改为原横频基数 $q/Q$，在其上另取 $Q[1,2]$ 的频带。即
$$
      G_q=\mu_X(\psi(qx)),\quad Z=J_X[f_n(Qm/q)],\quad
        s=q/(Qn),\quad Y=X^{[s]},\quad n=\lfloor c_0\log q\rfloor .
$$
此处 $c_0$ 可不依赖 $Q$，因[窄磁波 (4)][narrow]在每支固定横频带允许不同的前因子，却有公共的指数 $C_1^n$ 和公共余幂。该稿的单位首项假设由 (A) 在 $d=1$ 的 Taylor 展开及全正虚度的连接延拓得到。于是 (3) 的误差至多是 $C_Q q^{-\epsilon}$，长度事件改为 $\Lambda\le C_0 Qn/q$。先送 $q\to\infty$，故配对的正常数下盖不依赖 $Q$。把整枚 $G_q$ 移到测试一侧，$\|Z\|\le C m_X(s)$，得
$$
       n_X(q)\|G_q u\|^2
           \ge c\,n_Y(Qn)\ge c' (Qn)^{2\delta_-}
                        \qquad(q\ge q_0(Q)).
$$
令 $Q$ 任意大即得 (5)。用任意逆幂权时直接作交换谱上的逐点比较。

若两端仍平分一次读数，(4) 中将 $n$ 处的权和分母分别改成 $b_Y(Qn;J_Y f^{[n]})$、$m_Y(Qn)$。由于 $Q$ 固定，磁波替换的误差乘 $m_Y(Qn)$ 仍趋零。故
$$
        b_X(q)(1+b_Y(Qn))\ge c\,(Qn)^{4\delta_-}
                         \qquad(q\ge q_0(Q))
$$
的 $c$ 不依赖 $Q$。若 (2) 左侧有限，第一因子至多 $C(\log q/\log\log q)^{4\delta_-}$，第二因子至多 $C(\log\log q)^{4\delta_-}$，后一估计仅要求 $q$ 充分大于固定的 $Q$ 即可取同一常数。令 $Q\to\infty$ 即矛盾。

**范围。** $b_X(q)$ 大只保证单样本靠近质心的概率大。未给出小长度质量的同阶下界，不能把两个因子直接换成长度分布函数。(1) 用的是同一族中相距约 $\log q-\log\log q$ 的两枚切线，第二因子的控制不能在一般单条切线上另行假定。

[coeff]: ../../20261211-ising-c4-02-entropy/front/coefficient.md
[ratio]: ../../20261211-ising-c4-07-radial-comparison/pole/ratio.md
[narrow]: ../../20261211-ising-kac-fold/generator/central.md
[log]: ../../20261211-ising-kac-fold/generator/logarithm.md
[residue]: ../light/residue.md#回到线段
[operator]: ../../20261211-ising-c4-02-entropy/infinite/operator.md
[atom]: ../../20261211-c4-06-exterior-response/scalar/atom.md#一枚位置
[sector]: ../../20261211-ising-c4-07-radial-comparison/pole/sector.md
[centroid]: ../../20261211-tangent-uniqueness/shell/ground/centroid.md
