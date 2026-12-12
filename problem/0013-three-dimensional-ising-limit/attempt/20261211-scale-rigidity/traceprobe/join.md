# 热正则去掉时的两岸强极限

取[裸磁点 (1)–(6)](column.md)、[两岸损失 (1)–(5)](deficit.md)的实际切线及候选前提。沿用 t16v [四支反向 (1)–(6)][return]和[多项式型族 (1)–(6)][pencil]。本页加强为普通空间与型域的强收敛。仍以 $\Phi$ 表输入磁角零常数列，$\Phi_s=e^{-sM}\Phi$。取实 $s>0$，令
$$
        \mathcal A_s(z)=
       \begin{cases}
          U(z)\Phi_s,& \Im z>0,\\
          e^{s z^2} k_{\psi_s}(z)/\sqrt{2z},&\Im z<0.
       \end{cases}
$$
下半面用辐角在 $(-\pi,0)$ 的平方根。实轴上以下标 $+,-$ 区分。热因子已在两侧同时取掉 $r^2$ 部分。$W(z)$ 是[裸磁点 (4)](column.md)的普通向量，$P_z$ 为 Poisson 密度，$\mathcal V=\operatorname{Dom}\sqrt{H_0(0)}$。

## 结论

对任意有限个不在实轴的点 $z_j$ 与复数 $a_j$，有
$$
 \boxed{\quad
     \sum_j a_j\mathcal A_s(z_j)\longrightarrow
                         \sum_j a_j W(z_j)\qquad(s\downarrow0)
     \quad
     \begin{cases}
          \text{在 }\mathcal O,\quad \sum a_j=0,\\
          \text{在 }\mathcal V,\quad \sum a_j=\sum a_j z_j=0 .
     \end{cases}
          \quad}                                                    \tag{1}
$$
点可在两侧任意混合。对任意上半面点 $z$ 还有
$$
 \boxed{\quad
    (U(t)-U(z))\Phi_s\longrightarrow W_+(t)-W(z)
                         \quad\text{在 }L^2(P_z(t)dt;\mathcal O) .
             \quad}                                                 \tag{2}
$$
于是以 $J(z)=U(z)^*U(z)$ 记上半面的输入收缩，
$$
  \boxed{\begin{gathered}
      \sqrt{1-J(z)}\,\Phi_s\quad\text{有普通强极限},\\
      \lim_{s\downarrow0}
                  \langle\Phi_s,(1-J(z))\Phi_s\rangle=\mathfrak d(z)
                  =\langle\Phi,D_z\rangle .
   \end{gathered}}                                                   \tag{3}
$$
右边使用[损失稿](deficit.md)按质量段已证明绝对收敛的配对。对任意普通输入 $f$，由等距边值和 Poisson 恒等式，
$$
       \|\sqrt{1-J(z)} f\|^2
               =\int P_z(t)\|(U(t)-U(z)) f\|^2dt .
$$
取两枚热列之差和 (2)，再用[损失 (5)](deficit.md)即得 (3)。这同时说明该处的裸磁点量确是热正则下的平方范数极限。

## 两半圆

下设 $s\le1$ 且 $L=s^{-1/2}$。对 $|z|=L$ 两侧的弧有
$$
    \|\mathcal A_s(z)\|+
               L^{-1}\|\sqrt{H_0(0)}\,\mathcal A_s(z)\|
             \le C h(L^2)\left(1+\sqrt{L/|\Im z|}\right).
                                                                    \tag{4}
$$
上半圆由[裸磁点 (2)](column.md)及质量壳求和，角因子还可去掉。下半圆的普通范数也可直接用[四支反向 (5)][return]。为取型域，这里给出复热时一致的论证。

对 $|\sigma-s|\le s/4$、$b\ge0$，有
$$
           \|\mathbf1_{p>b}\widehat k_{\psi_\sigma}(p)\|
                         \le C g_X(s)e^{-c b^2/s}.
$$
在实直径 $[s/2,3s/2]$ 用[四支反向 (5) 前][return]，缩小指数吸收固定多项式。半径 $s/2$ 的两个半圆上，左侧的向量全纯且范数至多 $C g_X(s)$，因为 $\mathcal K$ 映射有界。内半径上实直径调和测度有统一正下盖，故逐标量两常数定理即可。沿 $p>0$ 按 $\sqrt s$ 宽度分段，对 $0<y=-\Im z\le L$ 用 Fourier 反演可得
$$
      \|k_{\psi_\sigma}(z)\|
                    \le C g_X(s)(s^{1/4}+y^{-1/2}).
$$
正侧逐段 Cauchy 后余下 $\sum_{j\ge0} e^{j+1-cj^2}$；负侧只用一次 Cauchy。因 $|z|=L$，乘 $e^{s z^2}/\sqrt{2z}$ 后即为 (4) 的普通范数上盖。对 $k_{\psi_s}(z)$ 作一次热时微分，只多 $C L^2$ 的代价。

实边有 $H_0(r)k_{\psi_s}(r)=-\partial_s k_{\psi_s}(r)$，由[四支反向 (1)][return]。内点按型有
$$
             H_0(z)k_{\psi_s}(z)=-\partial_s k_{\psi_s}(z).
$$
确实在每个固定圆盘取常数 $c_0$ 足够大，比较 $k_{\psi_s}(z)$ 与
$(H_0(z)+c_0)^{-1}(c_0-\partial_s)k_{\psi_s}(z)$，如[多项式稿的域证明][pencil]。两边普通范数在贴边紧段有界，因为正频部分 Fourier 可积，负频部分有界实边。后一点对 $k$ 和其一次热时导数均由四支逐纤维估计，对固定 $s$ 只需实轴上有界。故可用边值唯一性，在内点同时得到型域和全纯性。最后由
$\Re H_0(z)\ge H_0(0)/2-2L^2$ 的型序和微分上盖得 (4)。同一论证在任意固定热时下给 $\mathcal A_s$ 的局部边值上盖，原点附近至多 $C_s |z|^{-1/2}$，在弧积分和边值积分均可积。

## 跳量与收敛

对 $|t|<L$，置
$$
       Y^{[s]}(t)=\mathcal A_{s,-}(t)-\mathcal A_{s,+}(t)
                        =e^{s t^2}Y_s(t) ,
$$
在区间外令其为零。由[裸磁点 (3)](column.md)，
$$
       Y^{[s]}(t)\longrightarrow Y(t)\quad\text{在 }\mathcal V
                    \quad\text{几乎处处},
       \qquad
       \|Y^{[s]}(t)\|\le C h(t^2),\quad
       \|Y^{[s]}(t)\|_{\mathcal V}\le C(1+|t|) h(t^2).
$$
固定 $t$ 的型域收敛因为这些向量都在 $H_0(t)\le t^2$ 内。

令 $w$ 在穿孔圆盘内且不在实轴。上、下半圆的 Cauchy 式相加，得到
$$
      \mathcal A_s(w)=\frac{1}{2\pi i}
       \oint_{|\zeta|=L}\frac{\mathcal A_s(\zeta)}{\zeta-w}\,d\zeta
                -\frac{1}{2\pi i}
                       \int_{\mathbb R}\frac{Y^{[s]}(t)}{t-w}\,dt .
                                                                    \tag{5}
$$
第一积分按各自半圆用两份全纯函数。可在普通空间先取平行实边再趋近，或对固定型域测试用前述支配。两个端点的弧无贡献，原点小半圆也可消去。取 (1) 的有限表时，若 $\sum a_j=0$，合并后的核为 $O(|\zeta|^{-2})$。在普通范数下，(4) 给弧积分至多 $C h(L^2)/L\to0$。若再有 $\sum a_j z_j=0$，核为 $O(|\zeta|^{-3})$，故在 $\mathcal V$ 中弧积分也趋零。跳量积分按对应范数直接支配收敛，得 (1)。同一结论对一阶或二阶差商核取导适用，例如 $W''(z)$ 在型域中有意义。

为证 (2)，记以 $Y^{[s]}$ 代替 $Y$ 的[扣常数积分 (4)](column.md)为 $W^{[s]}$。有
$$
       W_+^{[s]}\longrightarrow W_+
                 \quad\text{在 } L^2((1+t^2)^{-1}dt;\mathcal O),
       \qquad W^{[s]}(z)\to W(z).
$$
前式把上半面函数除以 $z+i$，按[裸磁点稿 (5) 后](column.md)的分式展开。利用 $Y^{[s]}(t)/(t+i)\to Y(t)/(t+i)$ 的普通二次收敛及常数项的绝对收敛，后式直接用 (4) 的被积上盖。这里 $4\delta_+<1$。

在 $|t|<L/2$ 取 (5) 上边并减去 $z$ 处的等式，跳量给 $W_+^{[s]}(t)-W^{[s]}(z)$，弧项差至多 $C_z(1+|t|)h(L^2)/L$。其 Poisson 加权二次积分至多 $C_z h(L^2)^2/L$。在 $|t|\ge L/2$，以 $2\|\Phi_s\|$ 上盖原始差，Poisson 二次尾也至多 $C_z h(L^2)^2/L$。两者都趋零，仍用 $4\delta_+<1$。据此得 (2)。

## 任意角行的同一热列

把 $\Phi_s$ 放到同一静止零自旋、任意普通角行 $\ell$，相应收缩记为 $J_\ell(z)$。由 02 [角移行 (1)–(2)][shift]有 $1-J_\ell(z)\le1-J_0(z)$。所以这些列的 $\sqrt{1-J_\ell(z)}\,\Phi_s$ 各自也强收敛，且两热时之差的范数上盖可对全部 $\ell$ 一致。没有由此得到不同角行间的等号。

[return]: ../../20261211-tangent-uniqueness/shell/arrival/return.md
[pencil]: ../../20261211-tangent-uniqueness/shell/arrival/pencil.md
[shift]: ../../20261211-ising-c4-02-entropy/border/angle.md
