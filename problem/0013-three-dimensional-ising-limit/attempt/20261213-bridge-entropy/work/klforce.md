# 不指定径向度量的四弦比较与完整轨道的两个分支

采用[平衡角方向式](klbalance.md)、[扭角余幂及双边微分](klfiber.md)及其候选前提。以下 $S$ 是体无迹应力，$Q,P,V,Z,A,u,p$ 用平衡角稿第 2 节的单位，即
$$
   A=Q-Z,\qquad u=A/P,\qquad p=P/V,\qquad
   z=Z/P,\qquad \dot{\ }=r\partial_r .
$$
特别 $A,P,V$ 及其倒数一致有界，$Z\ge0$。本页的方向量不用磁二点的导数，也不从一条轨道选择度量。

## 1　四次配对可以各自重选角

保持短弦长度 $l$、中心距 $r$ 不变。固定充分小的 $a>0$，如 $1/8$。对 $s,t\in\{0,a\}$，第一、二弦的方向 $e,f$ 取
$$
         e\cdot n=s,\qquad f\cdot n=t,\qquad
                  e\cdot f=(1+\lambda)st ,
               \qquad 0\le\lambda\le3/2 ,
$$
其中 $n$ 为两中心连线方向。记四份普通磁四点为 $M_{st}(\lambda)$。只有 $M_{aa}$ 随 $\lambda$ 变化。支撑形成正体积四面体。令
$$
           \delta M_\lambda=M_{aa}(\lambda)-M_{a0}-M_{0a}+M_{00}.
$$
用 $h=l/r$，$D$ 及 $b$ 是[平衡角稿第 1 节](klbalance.md)的纯横向差及其固定角参数。则
$$
 \boxed{\quad
     \frac{b^2\delta M_\lambda}{a^4D}
          =\frac{R_\lambda}{V}+O(h^\eta),\qquad
     R_\lambda=\frac32 Q-\frac12 V+\lambda^2 V-2\lambda P .\quad} \tag{1}
$$
误差指数 $\eta>0$ 对参数、切线和尺度共同。$\delta M$ 换成负四累积量 $U$ 的相反差结论不变。

证明。两端分别减去各自方向平均，配对的改变量在 $\delta$ 中恰为零。用无迹双端短弦，除以 $c_S=G(l)^2\gamma(l)^2r^{-6}$ 的配对为
$$
 \tfrac32 Q(s^2-\tfrac13)(t^2-\tfrac13)
      -2P st (e\cdot f-st)
     +V\big[(e\cdot f-st)^2-\tfrac12(1-s^2)(1-t^2)\big]
     +O(h^\eta).
$$
这是[轴向稿 (3) 前][axis]的三个正交投影。代入角度得 (1)。两交叉 Wick 项之和的二次 Taylor 项只含常数和两种单端项，故混合差为 $O(G(r)^2 h^4)=o(D)$，有严格正余幂。

**单侧充分条件。** 在每一枚实际体切线上，若
$$
                  \liminf_{h\to0}\min_{0\le\lambda\le3/2}
                            \frac{\delta M_\lambda}{D}\le0
                           \qquad (r=1),                           \tag{2}
$$
则有 C。该角可以依每一枚场和每一个 $h$ 改选，无需任何连续性、共同坐标变换或特定的二点距离律。事实上只要求 $u>1$ 的场满足这个比较已足够。反之固定端取 $\lambda=1$ 得主项为零。下文证明 (2) 的强迫性，并给出即使 (2) 未知也成立的估计。

## 2　两个无条件导数和一道门槛

以 $x=u-1,\ y=1-1/p$ 表示比值偏差。由[平衡角稿 (3) 前](klbalance.md)的守恒式，
$$
 \begin{aligned}
       \dot{\log P}&=2y-x-3z,\\
       \dot u&=x(u+1+2/p+3z)-2y
                    =u^2+2u/p-3+3xz .
 \end{aligned}                                                     \tag{3}
$$
在任意尺度、任意 $\lambda$ 有
$$
 \boxed{\begin{aligned}
     \partial_{\log r}(\log P+u)
                          &=(u-1)(u+2/p+3z)-3z,\\
      \tfrac14\partial_{\log r}(A-3P)
                   &=R_\lambda - V\big[(3-2\lambda)p+\lambda^2-2\big].
 \end{aligned}}                                                    \tag{4}
$$
第二式左边等于 $\tfrac32(Q-2P+V)$。特别当 $p>1$，方括号在整个 $[0,3/2]$ 有严格正下界，只依赖 $p-1$ 的正下盖，因为它等于
$$
             (\lambda-1)^2+(3-2\lambda)(p-1).
$$
这是用 $3/2$ 作上限的原因。第一式在 $u\le1$ 则自动有方向，不需证明任何角比较。

若 (2) 在 $u>1$ 处成立，沿任一实轨道，每当 $x>0$，取使 $R_\lambda\le0$ 的参数。由配方，
$$
       0<x+z=\frac QP-1
             \le \frac{(2p-1)(p-1)-2(p-\lambda)^2}{3p}
             \le \frac{2p-1}{3}\, y .                             \tag{5}
$$
故每个 $x>0$ 连通区间都只有两种可能。

* 若 $p<1/2$，由 (3) 得 $\dot u>2$。正时间不能退出，违反有界性。
* 若 $p>1$，在 $x$ 充分小时有 $\dot u\le-cx$，常数共同。确实若 $1<p\le1+\delta$，(5) 给 $y\ge3x/(1+2\delta)$，并且 $z\le(1+2\delta)y/3$。取 $\delta$ 充分小，(3) 的括号至多 $4+O(\delta)$。若 $p\ge1+\delta$，则 $y$ 有正下盖，(3) 的括号始终有界，取 $x$ 足够小也成立。因此从区间任一点往过去推，$x$ 保持统一正下盖，至少为出发值和小量阈值的较小者。这个区间必延到负无穷，且 (5) 使 $p-1$ 在这段过去也有正下盖。由 (4) 第二行，$A-3P$ 在这段上以一致正速率下降，仍违反有界性。

所以整个实际集 $u\le1$。由 (4) 第一行有 $\partial_{\log r}(\log P+u)\le-3z\le-cB$，$B$ 是按六次标定的分离迹二点。用[轴向稿 (8)][axis]所用的正泛函与固定点选择，得到 C。所得势连续有界，证明从未对选中的角求导。

## 3　若 C 失败，有一条进入正区的物理轨道

上面的逆否定给出一枚实际切线，其 $u>1$ 且**整个**角参数段的 (1) 极限统一严格正。还可定量说明进入正区要付的费用。用 $\tau=\log r$，设
$$
      \mathcal R=(\min_{0\le\lambda\le3/2} R_\lambda)_+/V,\qquad
      x_+=(u-1)_+ .
$$
存在统一正常数使在 $0<x\le\epsilon$ 且 $p\ge 3/4$ 时
$$
                        \dot x\le-cx+C\mathcal R.                 \tag{6}
$$
确实在 (5) 右侧添 $2\mathcal R/(3p)$ 后无条件成立。若 $3/4\le p\le1$，这同时控制 $x$ 和 $|y|$。若 $1<p\le1+\delta$，可沿用第二节的小量估计。其余 $p$ 直接按 (3)。缩小 $\epsilon$ 得 (6)。在 $x>0,p\le3/4$ 时 $\dot x\ge2/3$，故若不再进入 $p>3/4$ 会与有界性冲突。

这给一个**未预设判号**的积分式。在任意 $[\tau_0,\tau_1]$ 上，
$$
 \boxed{\quad
    \int_{\tau_0}^{\tau_1}
          \big[Z+(u-1)_- \big]\,d\tau
         \ \le C\left(1+\int_{\tau_0}^{\tau_1} x_+\,d\tau\right).
      \quad}                                                       \tag{7}
$$
由 (4) 第一行积分即得。另在任何 $x>0,p\ge1+\delta$ 的区间 $J$，
$$
        c_\delta |J|\le C+\int_J V\mathcal R\,d\tau               \tag{8}
$$
由 (4) 第二行得。它允许大于 $\epsilon$ 的 $x$，也允许角方向在区间内反复更换。

**未解。** 尚无证据把真实格磁四点的混合差逐场压到 (2)；(6)–(8) 也尚未消除所有区间端点费用。与单项扭转的区别是这里不用跟踪任何外加的径向度量，只需在指定的一组姿态中找到一枚非正比较。

[axis]: ../../20261212-ising-trace-ward/axis.md
