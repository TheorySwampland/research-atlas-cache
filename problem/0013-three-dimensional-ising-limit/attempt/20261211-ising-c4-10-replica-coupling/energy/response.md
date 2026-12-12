# 互斥树的两种奇权及热代价

沿用[全树互斥 (1)–(7)](dilute.md)及[主端多数门 (4)](../extension/majority.md)。本稿区分单个父门归一、根奇磁响应和逐层相乘的量。涉及格极限沿用这些稿件中的候选前提。

## 两种正权

保留 $d_{2j}=(2j-1)!!\,\lambda^{2j}$，奇数阶可以取
$$
     d_{2j+1}^{\rm full}=(2j+1)!!\,\lambda^{2j},\qquad
     d_{2j+1}^{\rm maj}=(2j)!!\,\lambda^{2j}.                       \tag{1}
$$
第一种对应主端[树稿 (2)](../extension/tree.md)的高斯半腿。第二种只为互斥版使用。两者均有非负的形式电流权。第二种的形式实现是令 $r=\lambda |N(0,1)|$，父点向下用 $r\eta$，向上只用 $\eta/(\lambda\sqrt{2/\pi})$，$\eta$ 为公平号。端点因子按[全树稿](dilute.md)相乘即可。

在互斥后，$n$ 使用一条向父门的边时，$m$ 不用该边，故在这个结点的 $n$ 子边为奇数，$m$ 子边为偶数，合并的热子边数 $k$ 为奇数。若 $n$ 不用该结点的向上边，整个子树没有任何 $n$ 选择。因而奇根处实际要代入的递推只用奇 $k$。对 (1) 第二种，在每一个用到的结点，多数式的分母恰是 $(k-1)!!$，给精确的 $\mathrm{Maj}_k$。第一种则在奇 $k$ 时多一个 $(k-1)!!/k!!$。这个判断不适用于未删交边的版本。

两种正权都满足[全树稿 (7)](dilute.md)的阶乘上盖。该稿 (1) 的全树绝对误差和 (6) 的递推对两种奇权都成立，只需在 $m$ 磁响应这一行将 $xH_\lambda(x)$ 依次替换为
$$
 \boxed{\begin{aligned}
 T_{\rm full}(x)&=xH_\lambda(x),\\
 T_{\rm maj}(x)&=H_\lambda(x)J_\lambda(x),\\
 H_\lambda(x)&=e^{\lambda^2 x^2/2},\qquad
 J_\lambda(x)=\int_0^x e^{-\lambda^2 z^2/2}\,dz.
 \end{aligned}}                                                     \tag{2}
$$
事实上 $T_{\rm maj}'=1+\lambda^2 xT_{\rm maj}$，逐阶得到奇数阶导数正是 (1) 第二式。故多数版本的 $m$ 侧等于在正二次倾斜下读取同一个 $J_\lambda$，而 $n$ 侧只读原概率律下的 $J_\lambda$，另允许边系数的收缩。

## 单层响应

写
$$
 V_X=E X(f)^2,\quad Q_X=3V_X-\mathcal L_X(X(f)^3),\quad
 V(s,t)=a^2s^2 V_X+t^2 V_Y ,
$$
$Y$ 同理，$S(s,t)=asX(f)+tY(f)$，其中 $a$ 是两层原格单位之比，$\int f=1$。均取非负振幅。由独立性和翻号，
$$
         \mathcal L_X E_Y S(s,t)^3
                   =a s\left[3V(s,t)-a^2s^2 Q_X\right] .
$$
在原格上对四点按 GKS 先保留一种配对，再用 Lebowitz 三项上盖，得到 $0\le Q_X\le 2V_X$。固定非负非零光滑窗时，三近一远缺口还给 $Q_X>0$，该窗在归一实际切线紧集上有一致正下界。

用[全树稿 (6)](dilute.md)的记号，固定有界的入门振幅、$a$ 的正紧区间和 $0<\theta\le1$，小 $\lambda$ 时有
$$
 \boxed{\begin{aligned}
 Z_* &=1+\tfrac12\lambda^2 V(p,q)+O(\lambda^4(p+q)^4),\\
 \frac{p'_{\rm full}}p
      &=1+\lambda^2\left[V(p,q)-\tfrac12a^2p^2 Q_X\right]
                                             +O(\lambda^4(p+q)^4),\\
 \frac{p'_{\rm maj}}p
      &=1+\lambda^2\left[\tfrac12 V(p,q)-\tfrac13a^2p^2 Q_X\right]
                                             +O(\lambda^4(p+q)^4),\\
 \frac{b'}{\theta b}
      &=1-\lambda^2\theta^2\left[\tfrac12 V(b,c)
                                  -\tfrac16 a^2 b^2 Q_X\right]
                                             +O(\lambda^4(b+c)^4).
 \end{aligned}}                                                     \tag{3}
$$
第二坐标将 $a^2p^2 Q_X,a^2 b^2 Q_X$ 分别换成 $q^2 Q_Y,c^2 Q_Y$，方差项原样保留。分母为零时按连续延拓。各误差在所取范围内一致，这是 Wick 和固定窗远端上盖的直接结果。除以小振幅时，在相应分子的泰勒尾先减掉该振幅为零的值，再用一个振幅导数上盖，因翻号零值恰为零。

仅在两树的入门振幅相同 $(b,c)=(p,q)$ 且 $\theta=1$ 时，可在同一行相乘得到
$$
        \frac{p'_{\rm maj}}p\frac{b'}b
                 =1-\frac{\lambda^2}{6}a^2p^2 Q_X
                                   +O(\lambda^4(p+q)^4).            \tag{4}
$$
同样假设下，两坐标比的变化分别为
$$
 \begin{aligned}
  \log\frac{p'_{\rm maj}/q'_{\rm maj}}{p/q}
       &=-\frac{\lambda^2}{3}
              (a^2p^2Q_X-q^2Q_Y)+O(\lambda^4(p+q)^4),\\
  \log\frac{b'/c'}{b/c}
       &= \frac{\lambda^2}{6}
              (a^2b^2Q_X-c^2Q_Y)+O(\lambda^4(b+c)^4).
 \end{aligned}                                                      \tag{5}
$$
若一个结点的普通正负测试实际用不同振幅，(4) 的方差项不会一般抵消。也不能仅由一层 (4) 在以后的各层继续假定两树入门振幅相同。

## 奇边过多的费用

固定前面的辅助子树，按 $m$ 侧的正展开对新父结点的激活子边数 $K$ 计数。普通偶根及 $mX$ 远端磁标下的概率母函数，分别有极限
$$
  E_{\rm even} z^K =
       \frac{E H_\lambda(zS(p,q))}{E H_\lambda(S(p,q))},\qquad
  E_{{\rm odd},X} z^K=
       \frac{\mathcal L_X E_Y T(zS(p,q))}
            {\mathcal L_X E_Y T(S(p,q))}.                           \tag{6}
$$
后式要求 $p>0$，$T$ 取 (2) 所需的一种。这里等号表示已在本层取过极限，证明只须在[全树稿 (4)](dilute.md)的 $v_i$ 上多乘 $z$ 而不改旧子树。因而
$$
 \begin{aligned}
        \Pr_{\rm even}(K=0)&=1/Z_*,\\
        \Pr_{{\rm odd},X}(K=1)&=p/(p'Z_*).
 \end{aligned}                                                      \tag{7}
$$
这两种未乘任何 $n$ 读数的背景，在 $\lambda(p+q)$ 小时都只有 $O(\lambda^2(p+q)^2)$ 的剩余概率。第一、第二坐标的单子概率之比正好是 $(p/q)/(p'/q')$。

多层使用时，只要求从根开始沿唯一激活子边继续走，所到每个结点都只有一条激活子边；其它未走到的子树内部不作限制。这一事件在 $mX$ 单远标下的逐次尺度极限概率是
$$
                   \boxed{\qquad
                 \frac{p_0}{p_n}\prod_{j=1}^n Z_j^{-1}.
                         \qquad}                                  \tag{8}
$$
$Z_j$ 为每一层 (3) 的**单个父结点**归一因子。证明在每层奇读数的分子只取 $K=1$，并把所选子树的奇读数改为上一步同样受限的奇读数。其它子树仍用完整偶背景。按[全树稿的磁投影](dilute.md)，新受限系数等于旧受限系数除以本层 $Z_j$。归纳后除以未限的 $p_n$，即得 (8)。故两份单远标的这个事件概率之比只含两层端点的磁幅比，全部 $Z_j$ 抵消。

(8) 只限制 $m$ 本身的树边记录。加入 $n$ 门并按[主端的分量表](../extension/tree.md)着色以后，所需的是对物理格内的命中记录、以及该记录下输入叶的影响作比较。这里尚未证明它们的相同抵消。
