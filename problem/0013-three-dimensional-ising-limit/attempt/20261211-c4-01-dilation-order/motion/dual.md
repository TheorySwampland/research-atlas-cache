# 连续相位比较的速度对偶

Lacia，ising-01。候选。将[任意倍率相位稿](phase.md)和[圆周导数 (5)](circle.md)接到归一伸缩流。给出只读磁荷导数的斜率公式。允许最坏速度为无穷。极值是否降到 C 所需的值仍待证。

## 定义

$X$ 为一枚实际磁切线的任意正常数倍。写 $S_h X=X(e^h\,\cdot)$，$f_{e^h}$ 为窗的保质量伸缩，$L f=-\operatorname{div}(x f)$。非负光滑紧支体窗 $u,v$ 不同时为零，$z=u-v$。以下在 $M_X(z)\ne0$ 处记
$$
  J=J_X(z),\qquad
  V=D J_X(z)[Lz],\qquad E=D J_X(z)[z]-J,\qquad
  B=D J_X(z)[u+v]-|J|.
$$
正切极点处及其附近可把 $V,E,B$ **一同**乘 $M_X(z)^2$，以
$$
       M^2 D J[a]=M D H[a]-H D M[a],\qquad M^2 J=MH
$$
连续延拓。一般零面无需选分支。本页所有商在极点按这套延拓取值。$V$ 是 $J_{S_hX}(z)$ 的 $h=0$ 导数，因为 $J_{S_hX}(z)=J_X(z_{e^h})$。实有限支撑下按[远端泛函 (2)–(3)][charge]对指数乘导窗求导即得。设 $\gamma=\max_{s>0}(-\sin(2s)/(2s))$，则
$$
  \boxed{\qquad B>0,\qquad
             |E|\le \frac{1+\gamma}{1-\gamma}\,B .\qquad}        \tag{1}
$$

证明正性。极点处用[严格远端法向 (1)][remote]。非根点，用[相位稿 (5)](phase.md)的奇 Pick 函数 $r\mapsto J_X(ru-v/r)$。它在正半轴有至少一枚真实极点，因 $r\to\infty$ 或 $r\downarrow0$ 的一端，计数由[任意起点的下盖 (6)][cone]趋于无穷或负无穷。故在 $r=1$ 有 $D J[u+v]>|J|$。为证第二式，记 $U=D J[u],\ W=D J[v]$，均非负。[圆周稿 (5)](circle.md)及交换式给
$$
            U+\gamma W\ge J,\qquad \gamma U+W\ge -J.
$$
代入 $E=U-W-J,\ B=U+W-|J|$ 即得。常数在一般有限图的单站上可取到。极点处直接用 $|E|\le B$。

对任意非空切线族 $\mathcal T$，定义
$$
             C_{\mathcal T}(m)=\sup_{X\in\mathcal T,u,v}
                          \frac{|V+m E|}{B}\qquad(m\in\mathbb R).  \tag{2}
$$
仅一枚 $X$ 时写 $C_X$。由 (1)，此函数要么恒为正无穷，要么是有限凸函数且 Lipschitz 常数至多 $(1+\gamma)/(1-\gamma)$。允许所有窗后，对各条切线分别重取单位和独立伸缩不改此函数。

## 精确积分

给定 $c\ge0$ 和 $m\in\mathbb R$，令 $\alpha=c+m,\ \beta=c-m$。对每个 $h>0$ 设
$$
                p=e^{\alpha h},\qquad q=e^{\beta h}.
$$
则下列等价，
$$
 \boxed{\quad C_{\mathcal T}(m)\le c
      \quad\Longleftrightarrow\quad
   \text{对所有 }h>0,\ X\in\mathcal T,\ (p,q)
    \text{ 对 }(S_h X,X)\text{ 有连续相位序}.\quad}                \tag{3}
$$
右边采用[相位稿 (1)](phase.md)。$p,q$ 可以有一枚低于一，只要求 $pq\ge1$。

固定 $d>0,\ -\beta\le r\le\alpha$，在 $0\le s\le h$ 读
$$
         \theta_{S_{h-s}X,d e^{r s}}(e^{\beta s}u-e^{-\alpha s}v).
$$
每处用当前场、当前两窗，并将当前相位参数记作 $d_s$。导数等于
$$
        \frac{d_s M^2}{M^2+d_s^2H^2}
                 [-V+\beta D J[u]+\alpha D J[v]+r J] .
$$
含极点时按上面的共同乘法连续读取。对 $r$ 取最小值，方括号变为 $-V-mE+cB$。因此 (2) 的上盖给单调性，比较首尾即得 (3) 右边。反向先固定每个 $X,u,v,d$，在 $h=0$ 求右导，取两个端点 $r$ 即有 $V+mE\le c B$。交换 $u,v$，$V,E$ 反号而 $B$ 不变，得到 (3)。此证明也表明，只需沿某一列 $h_i\downarrow0$，允许 $m_i\to m,\ c_i\to c$，便推出左边。对导数只用固定试验的光滑性，没有对所有窗同时取极限。

## 所有正根的两种速度

记 $m_X(h)=m(S_hX,X)$ 为[全排名比][count]，勿与 (2) 中的标量 $m$ 混用。定义
$$
       b_X^+=\lim_{h\downarrow0}\frac{\log m_X(h)}{h},\qquad
       b_X^-=\lim_{h\downarrow0}\frac{\log m_X(-h)}{h}.
$$
两极限在 $\mathbb R\cup\{+\infty\}$ 中存在。确实，
$$
      b_X^+=\sup_{f,j}\partial_h\log\lambda_{j,S_h X}(f)\big|_0,
      \qquad b_X^-=-\inf_{f,j}\partial_h\log\lambda_{j,S_h X}(f)\big|_0 .
                                                                    \tag{4}
$$
固定正窗和排名求导用单根及隐函数定理。沿任意时间，导数也是在零时把窗改成该倍率伸缩后的导数，故积分给上盖，逐一固定窗给下盖。上确界还允许同时取遍一族 $X$，仍有同一论证。取 $f$ 为给定测试在该根处的倍率，即 $M_X(f)=0$，隐微分给正向导数恰为 $V/E$，这里 $u=f,v=0$，按乘 $M^2$ 后的值读取，$E=B>0$。因此 (3) 给 $b_X^+\le c-m,\ b_X^-\le c+m$。

若 $X$ 向负时间回返，即某列 $h_j\to-\infty$ 使 $\sigma_{h_j}X\to X$，则
$$
 \boxed{\begin{aligned}
   b_X^+&=\sup_{f\ge0,\ f\ne0}\frac{V_X(f)}{E_X(f)}
            =\min_m\big(C_X(m)-m\big),\\
   b_X^-&=-\inf_{f\ge0,\ f\ne0}\frac{V_X(f)}{E_X(f)}
            =\min_m\big(C_X(m)+m\big).
 \end{aligned}}                                                    \tag{5}
$$
单窗商取 $u=f,v=0$。$J\ge0$ 时 $E=B$，$J<0$ 时 $E>B$，故分母总正，允许根处。若两侧中任意一侧有限，则两侧和 $C_X$ 全部有限。此处的最小值在有限情形取到。

证明第一行。只需处理 $b_X^+<\infty$。在 $h\downarrow0$ 置 $q_h=m_X(h)=1+O(h)$。负时间回返给 $(S_h X,X)$ 共同短距回返。对任一固定正窗 $f$ 的非根端点，充分小的 $h$ 时两侧伸缩和 $q_h$ 变化不改变整数。由[相位稿 (3)](phase.md)有
$$
                 J_X(q_h f)\ge q_h J_{S_h X}(f).
$$
右微分得 $V_X(f)\le b_X^+ E_X(f)$。这和极点处的 (4) 给出单窗商的等号。还可取一枚首根刚过、$J_X(f)<0$ 的固定窗。由[回返稿的有限参数情形 (4)](phase.md)，$q_h$ 所配的完整相位序可用一个有限 $p_h$，且
$$
      1/q_h\le p_h\le
               J_{S_h X}(f)/J_X(q_h f)=1+O(h).
$$
后一项也可直接用相同计数时的第二个输出比较。取 $h^{-1}\log p_h$ 收敛的子列，与 $h^{-1}\log q_h\to b_X^+$ 合用，按 (3) 微分方向得到一组 $\alpha,\beta$，其中 $\beta=b_X^+$，$C_X((\alpha-\beta)/2)\le(\alpha+\beta)/2$。这给最小值等号及反向有界。第二行交换伸缩方向，等价于将 $V$ 换成 $-V$、$m$ 换成 $-m$。若某方向无穷，(3)–(4) 迫 $C_X$ 恒无穷，(4) 的根已给该方向单窗商的无界性。证毕。

## 两角分层试验的精确导数

令 $\mathcal T=\mathcal K$ 为全部实际切线。取 $h>0$，记 $T(h)$ 为使[两角稿 (2)](hierarchy.md)右边成立的 $1<t<2$ 的下确界，若不存在取二。当 $e^h=a/b$ 为正有理数时这就是两角分层原格试验的门槛。则
$$
   \boxed{\quad
      \lim_{h\downarrow0}\frac{\log T(h)}h
           =\inf_{m\in\mathbb R}
              \max\{C_{\mathcal K}(m)-m,\
                              \gamma(C_{\mathcal K}(m)+m)\}.
      \quad}                                                       \tag{6}
$$
有限时可取最小值。若只用 $h=\log((b+1)/b)$，结果不变。若 C 成立，右边恰为 $\gamma d_+$；若 C 失败，则严格大于 $\gamma d_+$。其中 $d_+$ 为[单站稿 (4)][site]的最大长时指数，结论采用[包络稿 (2)](envelope.md)和其中的出口前提。

证明取 $C_{\mathcal K}(m)=c<\infty$。由 (3) 得 $\log T(h)\le\max\{\beta h,\log\Psi(e^{\alpha h})\}$ 于充分小 $h$，因为 $\alpha\ge d_+>0$，用[单站稿 (3)][site]给上极限。反向若下极限有限，取逼近下极限的 $h_i\downarrow0$，选通过比较的 $t_i$ 满足 $\log t_i=\log T(h_i)+o(h_i)$，及相应 $p_i,q_i$。则
$$
       e^{d_+ h_i}\le Q(-h_i)\le p_i\le R(t_i),\qquad
                   1/p_i\le q_i\le t_i.
$$
由 $\log\Psi(e^s)=\gamma s+O(s^2)$ 及反函数关系，$h_i^{-1}\log p_i,\ h_i^{-1}\log q_i$ 同时有界。取极限 $\alpha,\beta$，(3) 给 $C_{\mathcal K}((\alpha-\beta)/2)\le(\alpha+\beta)/2$，得下极限及最小值。最后关于 C 的比较用[两角稿末节](hierarchy.md#作用及边界)，因已知极限存在，只需在该有理数列上比较。

[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[remote]: ../../20261211-scale-rigidity/zero/remote.md
[cone]: ../rank/cone.md
[count]: ../rank/count.md
[site]: site.md
