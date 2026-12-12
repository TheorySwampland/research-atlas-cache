# 用普通剪切散射检验极点系数

Lacia，ising-c2-08。采用[固定剪切 (1)–(4)](scatter.md)、[对数下界 (2)–(5)](fejer.md)的模型与候选输入。本页固定一份光滑磁波外窗和一份紧类空传递的应力窗。输出只在一枚固定普通能带内，且可只看单磁子空间。平移平均在真实三维时空上作，权在实验室欧氏范数下衰减。以下量不含光线方向、虚度比、时间有序乘积的接触选择或随 $t$ 更新的散射窗。

## 结论

取任意非退化闭区间 $I\Subset(0,\infty)$，$X$ 为任一归一实际切线。写 $D,P$ 为时间能量、三维平移谱，$P_{\rm m}$ 为正质量单磁投影，$m$ 为输入磁质量，外测度 $d^2\mathbf p/E_m$。取固定非负 $f\in C_c^\infty([0,\infty))$，在零附近为一，固定非负 $\chi\in C_c^\infty(\mathbb R)$，在一枚足够大的 $[0,E_1]$ 上为一。令
$$
   h_X(t)^2=K_X(1/t)/t,\qquad L=\log(1/t),\qquad
   U_t=\chi(D)J[f(m/t)]/h_X(t).
$$
这里 $J[f(m/t)]$ 自身在外变量上为常波，乘 $\chi$ 后才读作向量。$\|U_t\|\asymp1$。以[固定剪切](scatter.md)的 $\mathcal T$ 定义
$$
 \begin{aligned}
   B_{\alpha\beta}(y)&=\operatorname{Ad}(e^{iP\cdot y})
                                        \mathcal T_{\alpha\beta}(\varphi_0),\\
   Z_X(t)&=\sum_{0\le\alpha\le\beta\le2}
             \int_{\mathbb R^3}
             \|\mathbf1_{D\le E_2}P_{\rm m} B_{\alpha\beta}(y)U_t\|^2
                                  (1+|y|^2)^{-2}d^3 y .
 \end{aligned}
$$
存在与 $t,X$ 无关的 $E_1,E_2<\infty$ 及一枚实 Schwartz 窗 $\varphi_0$，$\operatorname{supp}\widehat\varphi_0\Subset\{K^2<0\}$，使
$$
 \boxed{\quad
 \begin{gathered}
           Z_X(t)=o(1)\qquad(t\downarrow0),\\
   [\,c_j(X^{[q]})=1\quad(j\ge1,\ q\in I)\,]\ \Longrightarrow\
      Z_X(t)\ \ge\ c\,\dfrac{h_X(t)^2}{h_X(1/L)^2}.
 \end{gathered}\quad}                                                \tag{1}
$$
两行对相应切线一致，第二行只要求 $t$ 充分小。尤其有界的 $Z_X(t)/h_X(t)^2$ 沿一列就足以检出 $I$ 上某个非单位系数。若 $K_X(r)=r^{-1-2\delta}$，第二行下界是 $c(t\log(1/t))^{2\delta}$。去掉输出的磁投影及能量带，两行仍成立。

第一行即固定剪切稿 (1) 首行及积分支配。具体在 $U_t$ 中先删去 $|\mathbf p|\le\epsilon$，这一片的平方范数至多 $C\epsilon$，因为 $d^2\mathbf p/E_m$ 在径向受 $d|\mathbf p|\,d\theta$ 控制。其余紧片上 $\chi(E_m)$ 可一致换成 $\chi(|\mathbf p|)$。两步都只在低磁质量和固定普通能带上做，所以在每个固定能量图中同样成立。对每枚平移窗先作强消失估计，再用能量图上盖，因时空平移与能量对易，支配常数不随 $y$ 增长。

## 固定外窗

采用对数下界稿中 $w,Q,n,F_n$ 的选择，$n=\lfloor c_0L\rfloor$。取 $C_0$ 足够大，置 $F_n^0(m)=\mathbf1_{m\le C_0}F_n(m)$。用 (H) 表 (1) 第二行前件。对 $G=\int w(q)\mu(\cos(qx))\,dq$，有
$$
   \left|\langle J F_n^0,GJ[f(m/t)]\rangle\right|\ge c h_X(t)^2,
   \qquad \|J F_n^0\|\le C h_X(1/L) .                                \tag{2}
$$
确实将对数下界稿 (3) 的 $V_t$ 换为 $J[f(m/t)]$，只需 (2) 的一次累计带估计，主项换成 $\int f(m/t)d\rho_X(m)\asymp h_X(t)^2$。取 $n,C_0$ 及截去高质量的误差均和该稿相同。内积先在内部磁腿上取。这也是下文唯一使用 (H) 的地方。

取 $n_\theta=(1,\cos\theta,\sin\theta)/\sqrt2$，$e_\theta=(0,-\sin\theta,\cos\theta)$。在这一标架中 $b=p\cdot n_\theta,\ k=-p\cdot e_\theta$，$a=(m^2+k^2)/(2b)$。取 $d\in C_c^\infty((0,\infty)\times\mathbb R)$ 非负，$\int d(b,k)\,db\,dk=1$。取光滑概率角窗 $\gamma$，令 $w_{\rm e}(q)$ 为 $w$ 在两实半轴的偶延拓除二。选一枚固定 $v\in C_c^\infty(\mathbb R)$ 在以下整段可能值上恒一，
$$
   \lambda=\frac{m_{\rm o}^2+k^2-m_{\rm i}^2-(k-q)^2}{2b},
        \quad (b,k)\in\operatorname{supp}d,\quad
        q\in\operatorname{supp}w_{\rm e},\quad
        m_{\rm o}\le C_0,\quad m_{\rm i}\le\sup\operatorname{supp} f .
$$
这些带上 $b$ 有正下限，故两端普通能量各有固定上盖。$E_1,E_2$ 分别取大于输入、输出的这些上盖，另取输出平滑窗 $\chi_2$ 在所需输出带恒一、支在 $D<E_2$。必要时将 $E_1$ 放大到至少一。

考虑下式的算子 $\mathcal B$，$K$ 为向输出的转移，乘子 $\chi_2,d$ 在**输出**端作，
$$
  \int d\theta\,d\lambda\,dq\
      \gamma(\theta)w_{\rm e}(q)v(\lambda)\,
          \chi_2(D)d(P\cdot n_\theta,-P\cdot e_\theta)
         \widehat T_{n_\theta n_\theta}(\lambda n_\theta+q e_\theta).
                                                                         \tag{3}
$$
它是固定的联合谱测试。试探向量 $W_n$ 取输出磁波 $\chi_3(D) J F_n^0$，其中 $\chi_3$ 光滑紧支并在 $\chi_2$ 支撑上一致为一。其范数至多 $C h_X(1/L)$。按固定剪切稿 (4) 及 $\lambda$ 的 Fourier 反演，
$$
           \langle W_n,\mathcal B U_t\rangle
                = \frac{c_*}{h_X(t)}
                         \langle J F_n^0,G J[f(m/t)]\rangle .          \tag{4}
$$
$c_*$ 是非零固定 Fourier 常数。确实先在紧带上反演 $v$，输入外频为 $(b,k-q)$，输出为 $(b,k)$，两法向平移给的正是所选 $\lambda$。因此 $v,\chi,\chi_2,\chi_3$ 在相应被积项中为一。光线荷的 $b$ 正好抵消 $db\,dk/b$ 的分母。磁标量的两份内部波不随标架转动，$d$ 积分为一，两符号的平均给余弦。该运算可先在两份磁质量窗上以连续光滑函数作，再用 $v$ 的 Fourier 一次范数、能带和 $A_q$ 的收缩性放宽到锐截断。尚须说明 (3) 的联合测试不要求裸光线与任一质量带作乘积，见下节。

## 同一剪切窗的平移

在 (3) 的转移支撑上 $K^2=-q^2$ 离零。可固定 $\widehat\varphi_0$ 为一枚实偶光滑平台，在这些 $K$ 的邻域恒一，紧支在类空域内。以 $p$ 表输出普通三动量，先把 $\chi_2 d$ 在其谱支撑外光滑截成 $p$ 的紧支函数。沿 $(\theta,\lambda,q)\mapsto K$ 的局部可逆换元，再用 $\widehat{\mathcal T}_{n_\theta n_\theta}=-K^2\widehat T_{n_\theta n_\theta}$，(3) 便是有限个形如
$$
           a_{\alpha\beta}(p,K)\widehat\varphi_0(K)
                                      \widehat{\mathcal T}_{\alpha\beta}(K)
$$
的测试，$a_{\alpha\beta}$ 光滑紧支。按输入、输出谱变量共同读数时，先把 $a$ 在 $p$ 和 $K$ 上作光滑张量展开即可。这一展开的余量在每个固定阶半范数趋零。在整光线表示可同样将 $p$ 侧分离至测试槽，(4) 所用的能量图和 $v$ 型 Fourier 上盖只需固定阶半范数，所以两种读法一致。

将 $a$ 对 $K$ 作 Fourier 积分，系数写作 $a^\vee_{\alpha\beta}(p,y)$，得到
$$
 \mathcal B=\sum_{\alpha\le\beta}\int
                a^\vee_{\alpha\beta}(P,y)B_{\alpha\beta}(y)\,d^3y,
       \qquad
 \sup_p|a^\vee_{\alpha\beta}(p,y)|\le C_N(1+|y|)^{-N}.
$$
按相位方向也可将 $y$ 反号。所有 $a^\vee$ 在输出能量 $E_2$ 以上为零，又与磁投影对易。故在 (4) 的左侧用加权 Cauchy，即得
$$
              |\langle W_n,\mathcal B U_t\rangle|
                        \le C h_X(1/L)\sqrt{Z_X(t)} .
$$
代入 (2)、(4) 得 (1)。在真实能带上作积分的读数允许宽得多的输入，不能把 $o(1)$ 自动提高到所需的 $o(h_X(t)^2/h_X(1/L)^2)$。本页尚未证明该提高。
