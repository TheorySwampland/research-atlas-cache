# 单磁根剪切的七点调和余量

采用[单磁剪切的逐阶展开](ray.md)、[单层判据 (1)–(3)](strip.md)、[格点任意阶差分 (5)][pin]、[固定斜镜字符][unit]及其候选输入。本页将要估计的量集中在一枚标记自旋的六个邻站。下一页作[四色权的改写](degree.md)。

置 $J=P_3-P_1$，$e=e_3$，$z_n=n e+n^2 e_2$，并定义
$$
     f_n(x)=E[\sigma_0 J(x)\sigma_{z_n+x-ne}].
$$
这也等于 $E[\sigma_{ne-x} J(ne)\sigma_{z_n}]$。两种写法中第二种更便于取七点差。令
$$
      (\Delta_{\rm lat} f)(x)
                    =\sum_{|v|=1}(f(x+v)-f(x)),\qquad
      D_n=n^2\frac{\Delta_{\rm lat} f_n(ne)}{f_n(ne)} .
$$
这里的 $J$ 是固定键差，$J_n$ 仍指[相邻三格](three.md)的磁斜率差，两者不要混同。

## 计算结果

$f_n(ne)>0$ 对充分大 $n$ 成立。以 $a(t)$ 表[切口稿 (4)](cut.md)中的径向系数，$t=\log n$，则某个 $\eta>0$ 满足
$$
      \boxed{\qquad
              D_n=-\frac{5}{a(t)} J_n+O(t^{-2-\eta}) .
            \qquad}                                                 \tag{1}
$$
因此
$$
  \boxed{\quad t W(t)|D_n|\ \longrightarrow\
        \begin{cases}
              0&\text{纯幂成立},\\
              +\infty&\text{纯幂失败}.
        \end{cases}\quad}                                           \tag{2}
$$
$W$ 为[迭代对数稿 (5)](logarithm.md)的乘积。失败时 $D_n$ 最终与[单层读数](strip.md)同号。慢支若 $c(u)\ne0$，有
$$
         \lim_n t^{1+\kappa} D_n
                        =-20\pi\kappa d_* c(u)/\Delta ,
                          \qquad d_*=b(\log B)^\kappa .             \tag{3}
$$
余量的来源是三维二次球谐乘 $r^{-3}$ 恰调和，若径向系数是常数，连续七点主项为零。

## 幂精度先换算为导数精度

在 $|y-e|\le1/4$ 的格网 $y=x/n$ 上，令
$$
                    U_n(y)=n^3 f_n(x)/G(z_n).
$$
有每个固定阶 $l$ 的格差上盖 $\|\Delta_{1/n}^l U_n\|_\infty\le C_l n^{-l}$，$\Delta_{1/n}^l$ 此处指任意 $l$ 次坐标单位差。实际上用 $f_n$ 的第二式，只移近磁点。其在半径 $c n$ 的小壳上的条件均值差按[格点差 (5)][pin]及再留一次缓冲至多 $C_l n^{-l}g_n$。$J$ 另在自己的小壳预测，上盖 $C n^{-3}$。将两者一起用[有号混合 (2)][rank]与远磁根配对，根先在半径 $|z_n|/8$ 的小壳上预测，付 $C g_{|z_n|}$，即得归一界。

[切口稿 (3)](cut.md)给某个 $c_0>0$，
$$
        U_n(y)=\frac{3l_D}{8\pi}
          |y|^{-3}\frac{y_3^2-y_1^2}{|y|^2}\,a(t+\log|y|)
                    +O(n^{-c_0}).                                  \tag{4}
$$
这里 $G(z_n+x-ne)/G(z_n)=1+O(n^{-1})$，坐标移动及磁梯度即可。由[剪切展开 (1)](ray.md)，$t_j\le t<t_{j+1}$ 时，可用 $s$ 的固定次数多项式 $P_j(s)$ 将 $a(t+s)$ 代到任意 $O_A(t^{-A})$，$s$ 在固定紧段。系数一致有界，由固定多个节点及 $a$ 有界即可。其在零处满足
$$
       P_j'(0)=J_n+O(t^{-2-\kappa}),\qquad
       P_j''(0)=O(t^{-2-\kappa})                                   \tag{5}
$$
在慢支成立，若 $A>3+\kappa$。这是[四点稿 (2)–(3)](probe-free.md)中关于 $a(t+s)-a(t)=sJ_n+O(t^{-2-\kappa})$ 的证明，适用于任意固定紧段，最后用多项式的固定节点控制系数。快支直接用常数。

取 $h=\lfloor n t^{-5}\rfloor/n$。对 $U_n$ 在 $e$ 的逐轴二阶中心差商，步长从 $1/n$ 换成 $h$，费用 $O(h)$。确实整数倍步长的二阶商是最小步长二阶商以三角权的平均，用三阶差上盖即可。再按 (4) 换成含 $P_j$ 的光滑函数，费用 $O_A(h^{-2}(n^{-c_0}+t^{-A}))$，最后换成真二阶导数只付 $O_A(h)$。取 $A=16$ 即够。故可在光滑主项上使用
$$
    \Delta_{\mathbb R^3}\big[r^{-3}Y_2(\widehat y)P_j(\log r)\big]
       =r^{-5}Y_2(\widehat y)
                       (P_j''-5P_j')(\log r),\qquad
       Y_2(\widehat y)=\widehat y_3^2-\widehat y_1^2 .
$$
代入 (5) 及 $a(t)\to\Delta>0$ 得 (1)。快支可在上述代换中直接取 $h$ 为充分小的 $n$ 负幂。(2)–(3) 由[单层稿](strip.md)与[三格判据](logarithm.md)立即得到。

[pin]: ../../20261212-ising-trace-ward/pin.md
[unit]: ../../20261212-ising-trace-ward/unit.md
[rank]: ../../20261211-tangent-uniqueness/higher/signed.md
