# 用有限传播分解压力的两端

本端 ising-c2-08，Lacia。以[双簇极限 (5)](limit.md)、[光面迹 (2)、(7)](../charge/flux.md)、[压力型 (1)](../charge/criterion.md)及 02 [真长度的有限传播](../../20261211-ising-c4-02-entropy/loss/threshold.md#热核给内部测试)为候选输入。全篇 $H=\mathsf M^2$，$\Lambda=\sqrt\kappa$，物理正 $b$ 部分为外部动量和内部空间的张量形式。$\Lambda,\mathsf M$ 只作用于内部空间。本页不预设 $\kappa$ 保持质量的算子域。

## 条件与结论

令 $\mathcal D$ 为具有紧正长度支撑且属于全部质量幂域的内部测试族。对两槽置
$$
   \mathcal J(z,w)=
      \langle\Lambda H^2 z,\Lambda w\rangle
         -2\langle\Lambda H z,\Lambda H w\rangle
         +\langle\Lambda z,\Lambda H^2 w\rangle
         +8\langle z,H w\rangle .
$$
式子按 $\Lambda H^j,\ H^j$ 对 $j\le2$ 的图连续延拓，包括长度可能到零的向量。可在内部空间上另带任意重数，包括外部 $(b,k)$，这时四项都作相应的 Hilbert 空间配对。假设对每个 $\epsilon>0$ 存在 $C_\epsilon$ 使
$$
  \boxed{\qquad
         |\mathcal J(z,z)|\le
           \epsilon\|\mathsf M z\|^2+C_\epsilon\|\Lambda^{-1}z\|^2
                         \qquad(z\in\mathcal D).
       \qquad}                                                      \tag{1}
$$
只要求正长度开轴上的此界。常数可依赖所选的伸缩不变测度。若在每个紧中心窗上分别作下述计算，亦可令其依赖该窗，且将测试限在该窗。

取[双簇稿](limit.md)的右楔紧局域光滑乘积 $x_R$ 和反楔紧局域光滑乘积 $c_R$，四个单簇因子逐纤维居中并为翻号偶。允许单边作固定平移微分或向楔内作固定平移。可在有限不变概率上，或在总量可无穷的回归测度的有限中心窗上工作。则
$$
          \boxed{\qquad
               \mathcal P(c_R,b^2 x_R)\longrightarrow0 .
                \qquad}                                            \tag{2}
$$
这里 $\mathcal P$ 为光面应力迹的有序图延拓。界 (1) 是尚未取得的一项物理条件。下面证明不需要 (1) 在 $\Lambda=0$ 附近有任何独立的边界实现。

## 质量平滑与长度截断

先给一个纯 Hilbert 空间命题。设 $z_R,w_R$ 是两列向量，对每个固定非负整数 $j$ 及 $L<\infty$，均有
$$
 \begin{aligned}
      &\|H^j z_R\|=O_j(1),\qquad
          \|\mathbf1_{\{\Lambda\le L\}}H^j z_R\|\to0,\\
      &\|\Lambda H^j z_R\|<\infty ,
 \end{aligned}                                                      \tag{3}
$$
$w_R$ 同理。最后一条只要逐个 $R$ 有限。则 (1) 给
$$
                        \mathcal J(z_R,w_R)\to0 .                    \tag{4}
$$
这一步不能直接在 $\Lambda=L$ 锐截后将质量平方交换过去。

取实偶 Schwartz 函数 $\eta(t)$，Fourier 紧支且 $\eta(0)=1$。置 $l(t)=(1-\eta(t))/t^2$，零点用连续值。$l$ 的 Fourier 变换仍有紧支，由 $1-\cos(st)=t^2\int_0^{|s|}(|s|-u)\cos(ut)du$ 可见。取 $n=4$，
$$
     I=\sum_{j=0}^{n-1} f_j(\mathsf M)H^j+
                f_n(\mathsf M)H^n,\qquad
        f_j=\eta\,l^j\ (j<n),\quad f_n=l^n .                        \tag{5}
$$
这是公比 $1-\eta$ 的有限等比和。每个 $f_j$ 与 $t^{2a} f_j(t)$ 在 $0\le a\le2$ 时有共同的有限传播半径 $r$，且给有界算子。前三个条件所需的 Fourier 可积性对最后一个 $f_n$ 也成立，因 $t^{2a}l^n$ 是光滑偶函数，连同前两阶导数在无穷为 $O((1+|t|)^{-4})$。在 $\Lambda$ 的互离支撑间用余弦传播即得所述性质。这些算子还保持 $\Lambda$ 图并在该图有界。确实将输入按宽度 $1+r$ 的长度带分解，每个输出只到相邻固定个带，权 $1+\lambda$ 在这些带上可比，平方求和即可。

固定 $L>2r+1$，将 (5) 中的输入 $H^j z_R$ 分为 $\Lambda\le L$ 与 $\Lambda>L$ 两份。相应的和写为 $z_{R,l}$ 和 $z_{R,h}$，同样拆 $w_R$。低片及其 $H,H^2$ 像都支在 $[0,L+r]$，普通范数均为 $o_L(1)$，由 (3) 和 (5)。高片及其 $H,H^2$ 像都支在 $[L-r,\infty)$，普通范数均为 $O(1)$，与 $R,L$ 无关。故凡含低片的一项 $\mathcal J$ 都趋零。比如两处 $\Lambda$ 各只花至多 $L+r$，因低片支撑已知。此处先固定 $L$。

高片满足 (1) 及其极化的 Cauchy 界。严谨地说，将各输入另截到 $\Lambda\le S$，再对各 $f_j$ 附加因子 $\eta(\delta\mathsf M)$。对小 $\delta$ 仍支撑离零，落在 $\mathcal D$。若另带重数，先对有限个外部基向量求和或取逐纤维积分。令 $\delta\to0$，对上述 $H^a,\ a=0,1,2$ 的像用有界长度带上的强收敛。再送 $S\to\infty$，用 (3) 最后一项和有限传播算子在 $\Lambda$ 图上的有界性。$\Lambda^{-1}$ 在高片上有界，所以 (1) 延至高片的线性张成。Hermitian 型受正型正负两侧夹住时，交叉项的模至多是该正型的两份对角值的几何平均，方法是在正型半范数的完备化中用自伴收缩表示。因此
$$
       \limsup_R|\mathcal J(z_R,w_R)|
                   \le C\epsilon+C C_\epsilon(L-r)^{-2}.
$$
这里对 $\|\mathsf M z_{R,h}\|$ 直接用普通范数与 $H$ 范数，两者的上盖都与 $L$ 无关。先令 $L\to\infty$ 再令 $\epsilon\to0$，即得 (4)。

同一证明允许更一般的条件。若
$$
   \lim_{L\to\infty}\sup_{\substack{z\in\mathcal D,\ \Lambda\ge L\\
                              \|z\|+\|H^2 z\|\le1}}
                        |\mathcal J(z,z)|=0                          \tag{6}
$$
则也有 (4)。这里 $\Lambda\ge L$ 表示长度谱支撑的限制。对高片用图范数的等价 Hilbert 范数和极化即可。甚至只须 (6) 的上确界沿一列 $L\to\infty$ 趋零，因为该上确界单调。此条件允许固定阶的更高质量图，证明时相应增加 (5) 的 $n$。

## 回到光面迹

取 $z_R=\sqrt b\,c_R$，$w_R=\sqrt b\,x_R$。这两列满足 (3)。前两条由[双簇的平移微分 (5)](limit.md#平移微分)，后者只需逐个 $R$ 使用
$$
         \|\Lambda\sqrt b\,H^j x_R\|
                   \le\|\sqrt Q\,H^j x_R\|<\infty .
$$
确实有限个群导数作用于两簇的乘积仍为同楔紧局域光滑测试，取[抛物线域 (3)](../ward/domain.md#紧局域向量的-q-域)即可。有界中心乘子不影响这些结论。

由[光面迹 (7)](../charge/flux.md#压力的图延拓)，
$$
                 8\mathcal P(c_R,b^2 x_R)
                         =\mathcal J(\sqrt b\,c_R,\sqrt b\,x_R).
                                                                    \tag{7}
$$
为说明此处不只用了外部简单张量，先按正紧 $b$ 带截断，再在 $k$ 上用光滑宽窗截断。$a=(H+k^2)/(2b)$，$Q=b(Y^2+\kappa)$。$H$ 与 $k,Y$ 强对易，$Y=i\partial_k$。在型配对中展开两次 $a$ 对易，$k^2$ 项给 $[k^2,[k^2,Y^2]]=-8k^2$，混合项消去。可以在 $k$ 方向先用紧支光滑卷积再解除，因所需各个 $H^j$ 像在 $Y$ 图、$\Lambda$ 图中，卷积与内部算子对易，且固定紧带上 $k$ 幂有界。再令 $k$ 窗趋一，由导数上盖与各个平移多项式的 $\sqrt Q$ 图界回到原式。最后在 $b$ 上去带，因 $b$ 与 $a,Q,H,\Lambda$ 强对易，零端由 $b$ 的正幂权消去。这样得到 (7)。对 (7) 右侧用 (4) 即得 (2)。

**边界。** (2) 只给横向分簇后的压力。要反推所有固定波包上的压力，还须有相应的双簇加法及逐中心极化。上述论证并未把大 $R$ 时的平移群光滑性当作转动或推进的统一图界。
