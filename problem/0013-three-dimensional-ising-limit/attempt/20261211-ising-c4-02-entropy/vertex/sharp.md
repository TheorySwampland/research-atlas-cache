# 调和剪切波的固定质量带无小幂损失

Lacia，ising-max-02。题定实际切线，使用[严格降能 (1)](timelike.md)、[普通质量带 (2)–(4)](jump.md)与[整角 (4)](../front/profile.md)（Git blob a1f0add815c0）及各自候选前提。改进 t16w [固定窗 (3)][split]（485e855e，e3a078462b32）的范数下界，证明不依赖该稿的质量分布公式 (2)。

## 结论

用 $h_X(q)=\sqrt{K_X(1/q)/q}$，$S$ 为静止自旋，$Z_q$ 按[接触 (1)–(2)](../balance/zero.md)。设 $X$ 的开线段缺陷不恒为零。对每个非空有界开段 $I_0\Subset(0,\infty)$ 和每个 $\lambda>0$，存在 $C>\lambda,\ c>0$，使对每个充分大的 $q$ 有
$$
 \boxed{\quad
      \left\|\mathbf1_{\lambda q\le M\le Cq}
          \mathbf1_{\{B_q\in I_0\}} U_q\right\|
               \ge c/h_X(q),\qquad
       U_q=\tfrac{q^2}2\Lambda^2 Z_q,\quad
       B_q=\frac{2MS}{q^2+M^2}.
       \quad}                                                       \tag{1}
$$
负开段取反射并改 $Z_q$ 的符号参数。另在 $I_0$ 对应的负位置开段，(1) 的证明给未移频剪切 $Z$ 的下盖，见 (3)。不需要令某个光向窗随 $q$ 的小幂缩小。

## 先把稳定窗换成真实剪切

取 $y<Y<z$ 的三窗，$y-Y$ 在 $-I_0$，使 $w=(Y-y)/(z-y)$ 足够近一，$\sqrt{w/(1-w)}>\lambda$。取 $g$ 支在 $y$ 的稍大邻域，等于一于 $f$ 支撑，并使 $\operatorname{supp}g-\operatorname{supp} i_1$ 紧含在 $-I_0$。外槽先取
$$
          \xi^{(e)}=\gamma(b)i_1(Y) Z^{(e)},
                    \qquad Z^{(e)}=-J_\ell H(eM)/2
$$
如[单团 (4)–(5)](cluster.md)，先不加内部截断。由该稿证明，和裸双磁点在这些小窗的配对读的都是同一开线段密度，与充分小的 $e$ 无关。故可在[普通质量稿](jump.md)中先选好一份非零主项的乘积测试和严格正频窗 $m$，不做该稿最后改用 $\mathcal V_\ell$ 的逼近。其乘 $b$ 后的配对及 $A_{X_q}$ 的误差同样与 $e$ 无关，因为守恒后只在该开片读裸配对，$A_{X_q}$ 在正紧段有共同固定阶光滑上盖。

令 $\theta$ 在 $\operatorname{supp}f$ 上为一，紧支于 $g$ 的支撑邻域，离开 $\operatorname{supp}i_1$。按[严格降能 (1)](timelike.md)取阈值 $c_0>0$。这时才把 $e>0$ 取为充分小的固定数，最后按普通质量稿 (4) 取固定 $B,L$ 和 $\psi=\psi_{L,B}$，使
$$
  \liminf_{q\to\infty}
       |\langle H_+\xi^{(e)},T_q(m)\psi\rangle|>0 .
$$
在 $i_1$ 支撑上有 $0\le G(\theta(Y+x))\le C\Lambda^2$。故在 $b\le R$、$L_\theta>c_0$ 上 $\Lambda$ 有固定正下界，可令 $Z^{(e)}=Z$。实际要替换的全波为
$$
      V_q=b\gamma(b)i_1(Y)e^{iqY}G(e^{iqx}g(Y+x))Z .
$$
它及 $H_+\xi^{(e)}$ 在普通范数中一致有界。确实 $|G(e^{iqx}g(Y+x))|\le C\min(1,\Lambda^2)$，对 $g$ 的各阶导数也成立，配 $Z$ 的正长度尾 $\|\mathbf1_{\Lambda>d}Z\|\lesssim d^{-1/2}$ 即可。两份波之差仅在 $L_\theta\le c_0$，因此由严格降能得
$$
       \langle H_+\xi^{(e)}-V_q,T_q(m)\psi\rangle=o(1).             \tag{2}
$$
这里不把固定小的 $e$ 乘增长量 $h_X(q)$ 作为误差，也不让 $e$ 随 $q$ 趋零。

按[两侧截取 (3)](gate.md)的证明，$V_q$ 去掉 $e^{iqY}$ 后有全部一致的横导数上盖，因而 $k$ 和 $a$ 截断仍成立。取质量稿的固定 $d,D$ 和足够小的横频余量，得
$$
 \boxed{\qquad
     \left(\int_{\operatorname{supp}i_1}
        \|\mathbf1_{\lambda q\le M\le Cq}
                   G(e^{iqx}g(Y+x))Z\|^2dY\right)^{1/2}
                         \gtrsim h_X(q)^{-1}.
      \qquad}                                                      \tag{3}
$$

## 换轴

取 $l(x)=g(Y+x)$，对所用 $Y$ 有 $l(0)=0$ 且各阶半范数共同有界。[整角稿 (4)](../front/profile.md)给
$$
        \mathscr R(q)G(e^{iqx} l)Z=-l(-B_q)U_q+O(q^{-1/2})
                                  \quad\text{于普通范数}.
$$
确实该稿中的 $\mathcal Y_q-U_q$ 只有两行 $|S|=2$ 的剪切修正，$|B_q|\le2/q$ 于这两行，被 $l(-B_q)$ 完全消去。换轴酉与质量对易。由 (3) 得 (1)，因为 $h_X(q)\lesssim q^{\delta_+}$，$\delta_+<1/4$。此处读的是实际 $U_q$，不由两种不同的条件见证合并得出。

[split]: ../../20261211-conformal-locality/marginal/split.md
