# 慢支的累计横面和及磁矩的平方平均

继续用[方向与速度](tangent.md)、[一步响应](step.md)及[横面检验](layer.md)的候选输入。记 $\tau=\log B$，$b,\kappa,u$ 取方向稿 (1)，令
$$
                  d=b\tau^\kappa,\qquad
                  V(R)=\sum_{n\ge R} n^3 S_D(n).
$$
这里的 $d$ 只记一个正系数。本页不再作低谱重数或球面 Hessian 非退化假设。

## 结论

在快支 $V(R)=O(R^{-\eta})$，某个 $\eta>0$。在慢支
$$
  \boxed{\displaystyle
         V(R)\sim\frac{\pi l_D^2}{8}\,
             \frac{\kappa^2d^2}{1+2\kappa}\,
                              (\log R)^{-1-2\kappa}.}               \tag{1}
$$
对任意给定 $\lambda>1$，在 $t\in[1,\lambda]$ 上有强二次收敛
$$
  \boxed{\displaystyle
       T^{1+\kappa}\lfloor e^{Tt}\rfloor^2
                      \sqrt{S_D(\lfloor e^{Tt}\rfloor)}
        \longrightarrow \sqrt{\pi/8}\,l_D\,\kappa d\,
                              t^{-1-\kappa}.}                      \tag{2}
$$
因而慢支的非负级数
$$
                \sum_{n\ge2} n^3(\log n)^p S_D(n)
$$
当且仅当 $p<1+2\kappa$ 时尾部收敛。特别，在候选前件下，$p=3$ 的收敛足以推出纯幂，等价于[横面检验 (1)](layer.md)的稀疏小量。仅看无权总量有限不能区分这些支。$V(R^2)/V(R)$ 在慢支趋于 $2^{-1-2\kappa}\in[1/8,1/2)$。这个比不含磁维数、应力定标或分块倍率。

## 势与实际步长的尖锐关系

在[方向稿的 Hermite 插值](tangent.md)上，使用 Choi 和 Hung 在[第 7 节 (7.22)–(7.23)][potential]保留的极限。其 $G_*$ 是势除以半径的 $\ell$ 次幂，故
$$
      U(x_j)/|x_j|^\ell\to a,\qquad
      U(x_j)\sim a b^\ell j^{-1-2\kappa}
             =\frac{\kappa^2 b^2}{1+2\kappa} j^{-1-2\kappa}.         \tag{3}
$$
最后的系数使用 $b^{\ell-2}=1/(a\ell(\ell-2))$。这个常数对下面的强收敛很重要。由[有限阶归约 (10)](jet.md)及 $w_j\gtrsim j^{-2}$，有
$$
           U(x_j)-U(x_{j+1})=(1+o(1))w_j^2 .
$$
这是 Taylor 一次项，$D^2U(x_j)\to0$，$\nabla U=-f+o(|f|)$。故
$$
               \sum_{i\ge j}w_i^2
                    \sim \frac{\kappa^2 b^2}{1+2\kappa}
                                                        j^{-1-2\kappa} . \tag{4}
$$
从 (4) 并用前后相邻起点的等价式可见，单项 $w_j^2$ 是右端的小量。按二倍指标窗口作 Cauchy 再求几何和，另得 $\sum_{i\ge j} w_i=O(j^{-\kappa})$。


把 $j^\kappa x_{\lfloor jt\rfloor}$ 在网格上作线性插值，任意正紧区间上一致趋于 $b t^{-\kappa}u$。其导数在 $[1,\lambda]$ 的二次范数平方由 (4) 趋于
$$
              \int_1^\lambda\kappa^2 b^2 t^{-2-2\kappa}\,dt .
$$
导数弱极限由分布导数确定，上式恰等于极限函数导数的模方积分。因而是强收敛。结合 $x_{j+1}-x_j=f(x_j)+o(w_j)$ 得
$$
           j^{1+\kappa} f(x_{\lfloor jt\rfloor})
              \longrightarrow -\kappa b\, t^{-1-\kappa}u
                           \qquad\text{于 }L^2([1,\lambda];E).     \tag{5}
$$
对正紧区间其余位置同理。这里没有使用逐点切向量收敛。将 $x$ 换成固定分离窗的 $F-F_*$，由[一步响应 (2)](step.md)得同一导数极限乘上 $\mathcal L_u(\mathbf h)$，即 (5) 的向量 $u$ 换为这个实数。还可用任何固定有限表同时取极限。因此
$$
       \sum_{i\ge j}|F_{R_{i+1}}(\mathbf h)-F_{R_i}(\mathbf h)|
                   =b|\mathcal L_u(\mathbf h)| j^{-\kappa}
                                              +o(j^{-\kappa}).
$$
先在固定倍数段取 (5) 的绝对一次范数，再用 (4) 后的尾界。即使方向对这张表不可见，余项估计仍有效。

## 回到整数层距

[横面检验 (2)](layer.md)在一整段 $[R_j,R_{j+1})$ 一致，故该段对 $V$ 的贡献为
$$
                   (1+o(1))\frac{\pi l_D^2}{8\tau} w_j^2 .
$$
此处使用 $\sum_{R_j\le n<R_{j+1}}1/n=\tau+o(1)$。任意起点的不整段可删，因一项 $w_j^2$ 是 (4) 的小量。代入 $j\sim\log R/\tau$ 即为 (1)。对 $n=\lfloor e^{Tt}\rfloor$，所在段指标与 $\lfloor (T/\tau)t\rfloor$ 之差一致有界。相邻 $w$ 比趋一，(5) 取模后允许这种替换。换 $T/\tau$ 到邻近整数也只改动有界份，故 (2) 成立。对 $V$ 在 $R=e^{2^j}$ 的相邻差取 (1)，各段乘 $(\log n)^p$ 的量级为 $2^{j(p-1-2\kappa)}$，得到临界级数的结论。

[potential]: https://arxiv.org/pdf/2405.17510#page=41
