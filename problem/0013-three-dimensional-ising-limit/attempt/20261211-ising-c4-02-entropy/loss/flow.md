# 只用负向伸缩的能量衰减

ising-c4-02，Lacia。此页与 [慢谱带](slow.md)、[单边应用](oneway.md) 给 [辅助振子](oscillator.md) 的加强，不再作不变平均。**负向能量衰减仍待证**。下面列出的前件不要求正向群保持质量能量域。

## 设定

取 $H,Q\ge0$ 自伴，$\mathcal E=\operatorname{Dom}\sqrt H$，$\mathcal V=\mathcal E\cap\operatorname{Dom}\sqrt Q$ 在 $\mathcal E$ 中图稠密。两型为 $h,q$，其和 $h+q/2$ 的算子记为
$$
                          T=H+Q/2 ,
$$
这里总是按闭型定义。$\mathcal V$ 取 $1+T$ 的型范数。内积第二槽线性。设 $U_t=e^{itD}$、$W_c=e^{icQ}$，且

* $U_t Q U_t^*=e^{2t}Q$。
* $W_c$ 保持 $\mathcal V$。存在 $\mathcal V$ 上的连续 Hermitian 型 $d$，对 $v,w\in\mathcal V$，
$$
  d(v,w)=\lim_{s\downarrow0}
        \left\langle v,\frac{U_{-s}-I}{-is}w\right\rangle,\qquad
  h(W_c v,W_c w)=h(v,w)+2c d(v,w)+2c^2q(v,w) .                       \tag{1}
$$
* 对某个 $\alpha>0$，$U_{-t}$ 在 $t\ge0$ 保持 $\mathcal E$，满足
$$
        \boxed{\displaystyle
                   \|\sqrt H U_{-t}v\|\le
                        C e^{-\alpha t}\|v\|_{\mathcal E}
               \qquad(t\ge0,\ v\in\mathcal E).}                     \tag{2}
$$

物理内部算子取 $H=M^2/2,\ Q=\Lambda^2$。磁场只需 $\alpha>d-1/2$，见 [单边应用](oneway.md)。[辅助振子条件 (1)](oscillator.md#条件) 蕴含本页 (2) 取 $\alpha=1$。本页的 $T$ 已直接用 $H$。

## Gaussian 的型恒等式

记 $F=e^{-Q/2}$。有
$$
          F:\mathcal E\to\mathcal V\quad\text{有界},\qquad
          \boxed{\displaystyle (T-Q-iD)F=FH}
                             \quad(\mathcal E\to\mathcal V^*).       \tag{3}
$$
$\mathcal V^*$ 为反线性对偶，$T-Q-iD$ 读作型。右边 $(FH)(w,v)=h(Fw,v)$。

**证明。** 由 (1) 两次施以群律得 $W_c^* D W_c=D+2cQ$ 的型式。$W_c$ 在 $\mathcal V$ 强连续且至多线性增长，因 (1) 给图范数连续，底空间强连续即足。对 Schwartz 函数 $f$ 或其加常数，Fourier 反演给
$$
 \begin{split}
     H f(Q) &= f(Q) H -2i f'(Q) D -2 f''(Q) Q,\\
     iD f(Q)&= f(Q) iD +2Q f'(Q) .                                   \tag{4}
 \end{split}
$$
全部等式按 $\mathcal V\to\mathcal V^*$ 读，左乘算子通过伴随作用于测试。对实 $f$ 还有
$$
        h(f(Q)v)=\Re h(v,f(Q)^2v)+2\|\sqrt Q f'(Q)v\|^2 ,            \tag{5}
$$
由 (4) 取二重对易子即得。若 $f$ 在正半轴取 $e^{-r/2}$，再取正半轴等于 $g=(2-f^2)^{1/2}$ 的光滑函数，两者都能延拓为常数加 Schwartz 函数。相加 (5) 得 $h(Fv)\le2h(v)+C\|v\|^2$，因为 $r(|f'|^2+|g'|^2)$ 有界。$\sqrt Q F$ 有界，因此按 $\mathcal E$ 的图稠密性得 (3) 第一项。在 (4) 代入 $f(r)=e^{-r/2}$，得到 $HF=FH+iF D-QF/2$ 和 $iD F=iF D-QF$，合并即是 (3)。两边此时都对 $\mathcal E$ 连续，故可由 $\mathcal V$ 延拓。

以后也用 $e^{-aQ}$ 对 $a\ge0$ 在 $\mathcal V$ 强连续。在 $a>0$ 由 (4) 所用的光滑函数演算。趋零时，(5) 的两函数相加给 $\mathcal E$ 上一致有界。对固定 $v\in\mathcal V$，$e^{-2aQ}v\to v$ 在 $\mathcal E$ 弱成立，因底空间强收敛且图范数有界。于是 (5) 给 $h(e^{-aQ}v)\to h(v)$，因为 $\sup_{r\ge0}r a^2 e^{-2ar}=O(a)$。再加 $q$ 的谱收敛即可。

## 受迫热方程

令 $v\in\mathcal E$，
$$
       u(t)=F U_{-t}v,\qquad r(t)=F H U_{-t}v .
$$
则 $u(t)\in\mathcal V$，$r(t)\in\mathcal V^*$，并且
$$
       (\partial_t+T)u=r,\qquad
       (T-Q-iD)u=r,\qquad
       \|r(t)\|_{\mathcal V^*}\le C' e^{-\alpha t}\|v\|_{\mathcal E}.
                                                                        \tag{6}
$$
第二式及估计由 (2)–(3)。第一式的导数可在 $\mathcal V^*$ 的弱意义下读。确实对 $s>0$，
$$
            u(t+s)=U_{-s} e^{-(e^{2s}-1)Q/2}u(t).
$$
因 $Qu(t)$ 是 Hilbert 向量，按 (1) 对右边从右微分得 $\partial_t u=-iD u-Q u$。这里配 $\mathcal V$ 中任意测试即可。为说明可积分，$u(t)$ 在紧时间上于 $\mathcal V$ 有界且弱连续，因底空间强连续和 (2)–(3)。故右导数配每一固定测试连续，给通常的积分式。

## 取出缓慢的谱

固定 $0<\beta<\alpha$，取 $P=\mathbf1_{[0,\beta)}(T)$。存在有界线性映射 $A:\mathcal E\to P\mathcal H$ 满足
$$
 \begin{split}
       A v&=P Fv+\int_0^\infty e^{sT}P r(s)\,ds,\qquad
             A U_{-t}v=e^{-tT}A v\quad(t\ge0),\\
       \|u(t)-e^{-tT}A v\|&\le C_\beta e^{-\beta t}\|v\|_{\mathcal E},\\
       \int_t^{t+1}\|u(s)-e^{-sT}A v\|_{\mathcal V}^2ds
                            &\le C_\beta e^{-2\beta t}\|v\|_{\mathcal E}^2 .
 \end{split}                                                         \tag{7}
$$
**证明。** 先用 $T$ 的有限谱投影读 (6)，可直接作常数变易。$P r(s)$ 的 Hilbert 范数受 (6) 右边的常数倍控制。因 $\beta<\alpha$，积分收敛，$P u(t)-e^{-tT}Av$ 的型范数至多 $C e^{-\alpha t}\|v\|_{\mathcal E}$。换起点也立即给第二个等号。高谱部分用
$$
   \|e^{-\tau T}(1-P)\|_{\mathcal V^*\to\mathcal H}
                      \le C_\beta (1+\tau^{-1/2}) e^{-\beta\tau}
                                   \quad(\tau>0)
$$
与 (6) 卷积，得第二行。对 $w=(1-P)u$，在有限谱投影上有
$$
      \tfrac12\partial_s\|w\|^2+\|\sqrt T w\|^2=\Re\langle w,r\rangle .
$$
右边利用 $\|w\|_{\mathcal V}^2\le(1+1/\beta)\|\sqrt T w\|^2$ 吸收一半，积分于 $[t,t+1]$，使用第二行再去谱上盖，得第三行。

令 $\mathcal P_0=\overline{\operatorname{Ran} A}$，取 Hilbert 范数闭包。由 (7) 它约化 $e^{-tT}$，从而约化 $T$。这个空间有关键性质
$$
      \boxed{\displaystyle
                  (T-Q-iD)v=0\quad\text{于 }\mathcal V^*
                               \qquad(v\in\mathcal P_0).}            \tag{8}
$$
由 (6)–(7)，对 $w\in\mathcal V$、$v\in\mathcal E$，置 $L_-=T-Q-iD$，则
$$
 \left|\left\langle w,L_-\!\int_0^1 e^{-(n+s)T}A v\,ds\right\rangle\right|
                  \le C_{\beta,w,v} e^{-\beta n}\qquad(n=0,1,\ldots).
$$
在 $P$ 上 $L_-$ 是到底空间对偶 $\mathcal V^*$ 的有界算子。以上是 $x=e^{-T}$ 的一份有限复测度的全部矩，支在 $[e^{-\beta},1]$，且在左端无原子。此矩界迫使测度为零。确实在 $|z|>1$ 将 Cauchy 变换展开为 $\sum_{n\ge0}m_n z^{-n-1}$，由界解析延拓到 $|z|>e^{-\beta}$。它在实轴上从上下半平面接到同一延拓，故测度在 $(e^{-\beta},\infty)$ 消失。最后一步也可把上下边值差对紧支光滑函数积分，直接用 Poisson 近似单位。由于 $\int_0^1 e^{-sT}ds$ 在 $P$ 上有有界逆，对每个此类配对取相应谱函数即得 $L_- A v=0$。按 $\mathcal P_0$ 上 $L_-$ 的有界性延拓即为 (8)。

以上不要求 $T$ 在零附近有谱隙或离散谱。使用半开区间 $[0,\beta)$ 正是为去掉矩估计容许的端点原子。
