# 单磁波在小正长度上的一致估计

Lacia，ising-06，2026-12-11，第一版。使用[零长度稿 (3)–(9)](front.md)及其候选输入，保留参数 $q$ 有限。此页不使用零集引理或任何回归假设。$J$ 代表单磁波，$\mu$ 为内部位置概率，$\Lambda^2=\mu(x^2)$，$g_L(M)=e^{-L M^2}$，$n_X(L)=\sqrt L K_X(\sqrt L)$。

## 结论

取任意 $N>1/\delta_-$，其中 $\delta_-=\alpha-1/2>0$。对固定紧集 $K\Subset(0,\infty)$ 及 $q>0$，记
$$
 \begin{aligned}
   b_{X,q}(L)&=\sup_{a,b\in K}
        \frac{|\langle Jg_{aL},\mu(e^{iqx})Jg_{bL}\rangle|}{n_X(L)},\\
   c_{X,q}(L)&=\sup_{a\in K}
        \frac{\langle Jg_{aL},\mu(\mathbf1_{|x|\le 1/q})Jg_{aL}\rangle}{n_X(L)} .
 \end{aligned}
$$
写 $L_j=2^jL_*$，$j\in\mathbb Z$。则
$$
 \boxed{\quad
     \sup_{X,q>0,L_*>0}
       \sum_{j:\ q^2L_j\ge1}
          \big(b_{X,q}(L_j)^N+c_{X,q}(L_j)^N\big)\le C_{N,K}.
       \quad}                                                       \tag{1}
$$
特别可把 $c_{X,q}$ 换成
$$
             \sup_{a\in K}
            \frac{\|\mathbf1_{\Lambda\le1/(2q)}Jg_{aL}\|^2}{n_X(L)}.
                                                                    \tag{2}
$$
因为在共同交换谱中，若 $\Lambda\le1/(2q)$，则
$\mu(\mathbf1_{|x|\le1/q})\ge1-q^2\Lambda^2\ge3/4$。式 (2) 同时计入零长度和小正长度。$q$ 固定时，所有切线上的这些量均随 $L\to\infty$ 趋零。这里没有声称趋零速度对切线一致。

## 保留频率的主要估计

沿用[零长度稿](front.md)中 $V_{q,L}$、$e_q(L)$ 及标度 $y=qLu,\ z=qLv,\ Y=qLU$。取 $a,b\in K$。在无量纲坐标中取中心
$$
    w_0=\frac{b}{a+b},\qquad D_0=\frac{2ab}{a+b},\qquad
    R_0=\frac{D_0}{\sqrt{w_0(1-w_0)}},\qquad
    (u_0,v_0,U_0)=(-R_0w_0,R_0(1-w_0),0).
$$
这些中心都在同一紧集，$u_0<0<v_0$ 且两隙有一致正下界。令 $R=v-u,\ w=(U-u)/R,\ \theta=w(1-w),\ D=R\sqrt\theta,\ l_0=\sqrt\theta/(2R)$。中心处有 $D/(2w)=a,\ D/(2(1-w))=b$。取有限个固定 $d_i>0$，用 $\chi(D/d_i)=1$ 的开集覆盖这些中心。各中心可选其中一份及半宽一致为正的相应小盒。记
$$
       S=q\sqrt L,\qquad
       E_q(L)=S^{-1}+\sum_i e_q(d_iL).
$$
取 $S$ 充分大，保证 $q^2d_iL\ge8$。由[零长度稿 (3)](front.md#指数补偿的质量能量)，
$$
        \sum_{j:\ q\sqrt{L_j}\ge S_0} E_q(L_j)\le C_K                \tag{3}
$$
其中固定 $S_0$ 只需依赖 $K$。首项为几何级数，各 $d_iL_j$ 仍为二倍格。特别没有对连续变化的中心逐点选择不同的能量序列。

在相应小盒写
$$
 \begin{aligned}
  B_{q,L}(u,v,U)
     &=2\pi l_0(1+i\partial_U D)^2\\
     &\quad\times
       \frac{\langle Jg_{LD/(2w)},\,
                     \mu(e^{iqx})Jg_{LD/(2(1-w))}\rangle}{n_X(L)}.
 \end{aligned}
$$
上式的参数由热积分在 $l_0$ 处的两个参数直接给出。任意固定阶的三个空间导数有一致上盖。确实对 $c$ 在正紧段，$j\ge0$，
$$
       \|\partial_c^j Jg_{cL}\|\le C_{j,K}\sqrt{n_X(L)}
$$
从磁质量积分即得，而 $\|\mu(e^{iqx})\|\le1$。频率 $q$ 在取这些空间导数时不变。

对盒内实测试 $A(u,v,U)=\eta(u,v)H(U)$，有
$$
 \begin{aligned}
  &\left|\int A\, B_{q,L}\,du\,dv\,dU-
       \frac L{n_X(L)}
         \int A\,e^{q\lambda}\ell_q\,du\,dv\,dU\right|\\
  &\qquad\le C_K\left[
       S^{-1}\|A\|_1+S^{-2}\|\partial_U A\|_1
                                +S^{-4}\|\partial_U^2 A\|_1\right].
 \end{aligned}                                                      \tag{4}
$$
这里 $\lambda=qLD$，$\ell_q$ 为[零长度稿 (7)](front.md#从偶剪切波读奇磁波)的配对。核对时先在该稿 (7) 的证明中保留 $\mu(e^{iqx})$。热积分相位 $\varphi(l)-D=R^2(l-l_0)^2/l$。在极小点附近以 $s=R(l-l_0)/\sqrt l$ 为变量，$s$ 的导数有统一正下界。提出 $n_X(L)$ 后，振幅连同一次导数有共同上盖，替换成中心值的误差在补偿后的 $S e^{-S^2s^2}ds$ 积分下为 $O(S^{-1})$。两端的振幅及固定次导数只有幂增长，可从 $e^{-cM^2 L/l}\le C e^{-\sqrt{L/l} M}$ 和滑动幂直接得到。故远离极小点的部分只花指数小量。微分移到测试上时，对 $e^{q\lambda}$ 后的余项分别含 $S^{-2}A\,\partial_U^2D$、$S^{-2}\partial_U A$ 及 $S^{-4}\partial_U^2A$ 的有界系数，遂得 (4)。

## 缩小测试与消矩

在 (4) 右侧第二个积分对应的图配对中用 $V_{q,d_i L}$，因 $\chi(D/d_i)=1$，配对值不变。按[零长度稿 (8)–(9)](front.md#用质量能量控制配对)作相同的谱分割，任取 $S^{-1}\le\epsilon\le1$。低能带取 $K_*\le\epsilon/\sqrt L$，高带用一次 $K_*$ 后按二倍求和。得到
$$
 \begin{aligned}
 &\frac L{n_X(L)}
      \left|\int A e^{q\lambda}\ell_q\,du\,dv\,dU\right| \\
 &\quad\le C_K\epsilon^{2\delta_-}\|\eta\|_2
       \left[\left(1+\epsilon^{-1}\sqrt{e_q(d_i L)}\right)\|H\|_2+
                      (S\epsilon)^{-1}\|H'\|_2\right].
 \end{aligned}                                                      \tag{5}
$$
这次必须保留 $H'$。因为 $d_i$ 在固定正紧段，质量波底范数的常数可共同选取。

若 $E=E_q(L)$ 在一固定正数以上，则 $b_{X,q}(L)\le C_K$ 即够。对小的 $E$ 取 $\epsilon=\sqrt E$，满足 (5) 的范围。取整数 $m\ge1$。在中心的三个坐标分别使用半宽 $h$ 的一维光滑测试，支在小盒中，积分一，前 $m-1$ 个正次矩为零。可取固定光滑近似单位，逐次加其导数消去对应矩，得到固定形状再缩放。因为 $B_{q,L}$ 的 $m$ 阶导数一致有界，积分值与中心值的差至多 $C_{m,K}h^m$。此时
$$
      \|\eta\|_2\|H\|_2\le C_m h^{-3/2},\quad
      \|\eta\|_2\|H'\|_2\le C_m h^{-5/2},\quad
      \|\partial_U^j A\|_1\le C_m h^{-j}\quad(0\le j\le2).
$$
在 (4)–(5) 中取 $h=c_K E^{\delta_-/(m+3/2)}$。因为 $S^{-1}\le E$，$S^{-1}E^{-1/2}h^{-1}\le C_K$，(5) 的两项同受 $C_{m,K}E^{\delta_-}h^{-3/2}$ 上盖，(4) 余项至多 $C_{m,K}E$。故
$$
                |B_{q,L}(u_0,v_0,0)|
                   \le C_{m,K} E_q(L)^{\delta_- m/(m+3/2)}.
$$
中心的系数 $2\pi l_0(1+i\partial_U D)^2$ 模有共同正下界。取全部中心的上确界，选 $m$ 使 $N\delta_- m/(m+3/2)>1$，用 (3) 和 $E_q$ 的一致上盖，即得 (1) 中的 $b_{X,q}$ 项。遗漏的 $1\le q\sqrt{L_j}<S_0$ 只有固定多个尺度，用平凡上盖。

## 由振荡转成小位置

取 $q>0$ 固定，按 $t\in[-1,1]$ 上的概率密度 $(1-|t|)$ 平均 $\mu(e^{iqtx})$。结果为
$$
          \mu\left(\left(\frac{\sin(qx/2)}{qx/2}\right)^2\right)
                   \ge c\,\mu(\mathbf1_{|x|\le1/q})
$$
有绝对 $c>0$。故由 Jensen 不等式及 $b_{X,-s}=b_{X,s}$，
$$
           c_{X,q}(L)^N\le C_N\int_0^1 b_{X,tq}(L)^N\,dt .
$$
对 $L=L_j,\ q\sqrt{L_j}\ge1$ 求和。$\{tq\sqrt{L_j}\ge1\}$ 内用已证部分，余下用平凡上盖，逐 $j$ 只花 $C/(q\sqrt{L_j})$，仍可求和。这证明 (1)。

## 几个后果及边界

* 对每条切线、每个固定物理长度 $A<\infty$，有
    $$
        \lim_{L\to\infty}
            \sup_{a\in K}\frac{\|\mathbf1_{\Lambda\le A}Jg_{aL}\|^2}{n_X(L)}
                         =0 .
    $$
    可在 (1)–(2) 取 $q=1/(2A)$，将 $K$ 扩至包含 $[1,2]K$ 后用一根二倍格覆盖全部 $L$。$A=0$ 由任意正 $A$ 的结果包含。固定 $q$ 的 $b_{X,q}$ 同理。
* 对任意伸缩不变概率 $\pi$，写 $F_X(t)=\langle Jg_1,\mu(\mathbf1_{|x|\le t})Jg_1\rangle/n_X(1)$。由伸缩换元和 (1)，
    $$
        \int\sum_{j\ge0} F_X(2^{-j/2})^N d\pi(X)\le C_N .
    $$
    的确 $F_{\sigma_{\log \sqrt L}X}(1/\sqrt L)$ 恰是 $L$ 时读取 $|x|\le1$ 的归一化压缩。由单调性，在几乎每条轨道的给定点有 $F_X(t)=o(|\log t|^{-1/N})$，在 $L^N(\pi)$ 也成立。用 (2) 可换成相应长度分量。
* 在 (1) 对同一二倍格先固定有限个 $j$ 再令 $q\to\infty$，用[零长度稿 (2)](front.md#结论)，即可把其中 (1) 的指数 $7/(4\delta_-)$ 改成任意 $N>1/\delta_-$。

(1) 对所有实际切线一致，但 $q$ 必须在同一份求和中固定。它没有给每枚切线在一固定热尺度上相对于 $t\downarrow0$ 的统一衰减率，也没有证明正长度的磁压缩等于参考长度。本文使用本目录[零长度稿](front.md)第一版和其所列上游版本。
