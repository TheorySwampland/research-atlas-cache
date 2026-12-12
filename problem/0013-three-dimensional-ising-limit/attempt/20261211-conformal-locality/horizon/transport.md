# 相邻层等距的两端相位和一阶微分式

Lacia。采用[相邻层匹配 (1)–(7)](match.md)、[全半径谱尾 (3)–(4)](axis.md)、12 [长度纤维 (1)–(3)][fiber]及所列候选输入。以下仍在同一实际切线的奇正质量内部空间。$j\ge1$ 固定，$H_\pm=\mathcal K_j,\mathcal K_{j-1}$，$I:H_-\to H_+$ 是包含，$W:H_-\to H_+$ 是匹配稿的部分等距。记
$$
   D_\pm=M\sqrt{1-S^2/j^2}\big|_{H_\pm},\qquad
   d_\pm=T_\pm-X_\pm^2/j^2,\qquad
   C=\sqrt{d_+}-W\sqrt{d_-} I^* .
$$
$D_-$ 图与低带质量图等价，而 $D_+$ 消去最高两行。$D_+=I D_- I^*$，按零延拓。$C$ 的 $R_+$ 循环空间记为 $\mathcal G$，投影记为 $P$。12 给出等距 $\mathcal U:\mathcal G\to H_-$，使
$$
     D_- I^*(f(R_+)-I f(R_-)I^*)=-\mathcal U f'(R_+)C
                                                                    \tag{a}
$$
对光滑紧窗成立，允许在零点非零。$P$ 与 $R_+$ 对易，$\mathcal G\subset\operatorname{ran}W$，由匹配稿 $WW^*=\mathbf1_{d_+>0}$ 及 $C$ 定义即可。$\mathcal U$ 在 $\mathcal G^\perp$ 补零。

## 相位

两端的强极限为
$$
 \boxed{\qquad
    e^{i\lambda R_-}\mathcal U e^{-i\lambda R_+}
                   \longrightarrow -i\operatorname{sgn}(\lambda)\, W^* P
                            \qquad(\lambda\to\pm\infty).
       \qquad}                                                      \tag{1}
$$
与 $W$ 在匹配稿的两端同号不同，取了降阶质量平方根后的等距在两端异号。

由全半径稿 (4) 的截断证明，(a) 可取实相位 $f(r)=e^{-i\lambda r}$，对任意普通输入成立。先取 $v\in H_+\cap\operatorname{Dom}M$，则
$$
 \begin{aligned}
     i\lambda e^{i\lambda R_-}\mathcal U e^{-i\lambda R_+}Cv
       &=e^{i\lambda R_-} I^*D_+e^{-i\lambda R_+}v
            -e^{i\lambda R_-}D_- e^{-i\lambda R_-} I^*v .
 \end{aligned}                                                       \tag{2}
$$
对任一带上的固定质量图向量 $u$，
$$
    |\lambda|^{-1}e^{i\lambda R_\pm}D_\pm e^{-i\lambda R_\pm}u
                           \longrightarrow \sqrt{d_\pm}u
                     \qquad\text{强}.
$$
确实由[整数速度稿 (5) 后](integer.md#联合速度的离散性)的联合强预解，先在有界谱窗上成立。相位下的质量型和转动生成元式给左端模平方趋于 $\langle u,d_\pm u\rangle$。这足以升至强收敛。也可先由平方根的谱截断与共同范数界得弱收敛，再用极限范数。将 (2) 除以 $|\lambda|$，第一项还乘匹配稿 (2) 的 $I_\lambda^*$，作用于 $\sqrt{d_+}v\in\operatorname{ran}W$。故右边强趋
$W^*\sqrt{d_+}v-\sqrt{d_-} I^*v=W^*Cv$。由稠密性及一致有界性，(1) 先对 $Cv$ 成立。将 $\lambda$ 平移任一固定实数，利用 $W$ 的长度交织，即可覆盖所有 $e^{itR_+}Cv$，这些向量的闭张成就是 $\mathcal G$。再在其正交补使用零延拓，即得 (1)。

## 一阶式

记
$$
           L=\mathcal U^* D_-:\operatorname{Dom} M|_{H_-}
                                         \longrightarrow\mathcal G,
             \qquad K=P W\sqrt{d_-}.
$$
在低带质量一阶图上有精确的相位律和乘积律
$$
  \boxed{\begin{aligned}
       e^{i\lambda R_+} L e^{-i\lambda R_-}&=L+i\lambda K,\\
       L f(R_-)&=f(R_+)L-f'(R_+)K .
  \end{aligned}}                                                     \tag{3}
$$
$f$ 可取任意光滑紧窗，$K$ 交织长度。这里不需假设 $\mathcal U$ 的像约化 $M,S$。

证明。对 $u\in\operatorname{Dom}M|_{H_-}$、$v\in\operatorname{Dom}M|_{H_+}$，从 (2) 得
$$
 \begin{aligned}
   i\lambda\langle e^{i\lambda R_+}L e^{-i\lambda R_-}u,Cv\rangle
    &=
    \left\langle u,
       \left(e^{i\lambda R_-} I^*D_+^2 e^{-i\lambda R_+}
                   -e^{i\lambda R_-}D_-^2 e^{-i\lambda R_-} I^*\right)
                  v\right\rangle .
 \end{aligned}                                                       \tag{4}
$$
内积右线性。右侧按质量两图读，由[匹配稿 (5)](match.md#混合主项)的伴随式及同带的整数速度公式，是常数项为零的至多二次多项式。二次项系数为
$$
      \langle u,(W^* d_+-d_-I^*)v\rangle
             =\langle K u,Cv\rangle .
$$
将 (4) 除以 $i\lambda$，常数项以 $\lambda\to0$ 确定。相位在质量图上强连续，由普通强连续、(5) 型范数及图闭性可见。一次项为 $-i\lambda\langle K u,Cv\rangle$，把标量放回第一槽正是 (3) 所用的符号。

此时首式只按对 $Cv$ 的配对证明。令 $B_\lambda=e^{i\lambda R_+}L e^{-i\lambda R_-}-L-i\lambda K$，则 $\langle B_\lambda u,Cv\rangle=0$。由 $K$ 交织，
$$
       B_{\lambda+s}-B_s=e^{isR_+} B_\lambda e^{-isR_-} .
$$
利用 $e^{-isR_-}$ 在低带质量图上可逆，故 $B_\lambda u$ 与全部 $e^{-isR_+}Cv$ 正交。它本身落在 $\mathcal G$ 内，遂为零。Fourier 积分即给次式。

## 两枚磁向量

取 $R$ 充分大，$z_+=z_{R,j},z_-=z_{R,j-1}$。对实光滑 $f$ 在非负轴支于 $[0,R)$，记 $f_\pm=f(R_\pm)$。有
$$
 \boxed{\begin{aligned}
        \mathcal U^* D_- f_- z_-&=-P W\sqrt{d_-}\,f_-'z_-,\\
        \mathcal U^* I^*D_+ f_+ z_+&=-P\sqrt{d_+}\, f_+' z_+ .
 \end{aligned}}                                                      \tag{5}
$$
因为 $z_-$ 本身未必在质量一阶图，不能直接对 $z_-$ 套用 (3)。

先取光滑 $g$ 在 $[0,R)$ 内紧支，$g=1$ 于 $f$ 支撑的稍大邻域。按[整数速度 (3)](integer.md)，$g_- z_-$ 在质量图中。断言 $L g_- z_-$ 在 $f$ 的支撑上为零。取任一光滑窗 $\phi$ 支在该邻域内，$v\in H_+$ 任意，写 $U_\phi=\int\phi(s)A_s ds$ 如全轴稿。由 (a) 有
$$
       \langle L g_- z_-,\phi(R_+)Cv\rangle
                  =\langle D_- g_- z_-, D_- I^* U_\phi v\rangle .
$$
对右侧先把两份降阶质量换为中间一枚
$D_h=2(1-S^2/j^2)(1-\cos(hM))/h^2$。它把 $A_s v$ 送到低带中 $R_-\le s+h$ 的部分。其低于 $s-h$ 的投影为零，因为在更小半径的低带测试上移槽后，$A_s$ 消去所得波。故 $I^*D_h U_\phi v$ 在 $h$ 充分小时支在 $g=1$ 的区域，可以把第一槽的 $g_-$ 去掉。又因其磁系数为零，由 $z_-$ 的定义得配对为零。取 $h\downarrow0$ 回到上式，证得断言。最后用 (3) 次式于 $g_-z_-$ 即得 (5) 首式。

第二式将 (a) 用在 $z_+$ 上，与首式相加。此处 $I^*z_+$ 在 $R_-\le R$ 内的投影就是 $z_-$，故在 $f_-$ 及 $f_-'$ 处都可替换。投影 $P$ 在第二式保留，因为 $\sqrt{d_+} f_+' z_+$ 自身未必属于 $\mathcal G$。

**边界。** 一阶式只在压缩长度之间。没有把 $P$ 与所有速度乘子互换，也没有把 $\mathcal U$ 当成 $W^*$。

[fiber]: ../../20261212-ising-12-scale-flow/fiber.md
