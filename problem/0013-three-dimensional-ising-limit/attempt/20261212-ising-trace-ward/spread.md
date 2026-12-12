# 两枚原格根下水平键重差的高度二次矩

Lacia，`ising-trace`。题定三维临界零场无限自由态。使用[固定定标 (1)–(2)](unit.md)、[总键重 (1)–(5)](transport.md)、[剪切下盖 (2)–(3)](ratio.md)、[双磁系数 (1)–(3)](shear.md)、`t16w` [系数符号 (1)][seven]、[平面剪切 (1)][moment]、[调和矩判据 (1)–(2)][criterion]与相应上游候选。这次只数**带两枚根的一份原格整数流**。数字 $1/6$ 来自 `t16w` 的调和矩和剪切公式，本页给出不含应力常数、无真空扣除的格点比值及严格尾部。未证明需要的方向。

## 量与门槛

取正偶整数 $R$，两根为 $\pm R e_1/2$。零场流取这两站为奇集，用边重 $\beta_c^k/k!$。写 $N_b$ 为每条无向键的整数重数。在无限图下先对每枚固定键取自由耗尽的均值。对 $z=(x,t)$，置
$$
 U_R(z)= E_{\rm 两根}\,\tfrac12\sum_{\pm}
        \big(N_{\{z,z\pm e_1\}}-N_{\{z,z\pm e_2\}}\big),\qquad
 u_R(t)=\sum_{x\in\mathbb Z^2} U_R(x,t).
$$
根方向为第一轴，第二轴是一个横向，第三轴读高度。无源流的同站均值差由立方群恰为零。定义
$$
                  M_R=\frac{\sum_{t\in\mathbb Z}t^2 u_R(t)}
                                  {R^2\sum_{t\in\mathbb Z}u_R(t)} .
$$
各层绝对收敛，两行的高度级数也绝对收敛。分母去掉 $R^2$ 后有共同正上下界，$|M_R|\le C$。有
$$
 \boxed{\qquad
    \text{完整 C}
     \quad\Longleftrightarrow\quad
       \liminf_{R\to\infty} M_R\ge\tfrac16
     \quad\Longleftrightarrow\quad
       M_R\longrightarrow\tfrac16 .
 \qquad}                                                            \tag{1}
$$
这里 $u_R(t)$ 是有号量，不假定每一层都非负。下文另有大高度正号和同阶。把分母保留为真正总重差，免去磁斜率及未知格点单位。

## 总量

写 $J=P_1-P_2$，$P_i(z)=\sigma_z(\sigma_{z+e_i}+\sigma_{z-e_i})/2$。置
$$
          B_i^R=\sigma_{-R e_i/2}\sigma_{R e_i/2},\quad
          q_R=E B_i^R,\quad Z_R=B_1^R-B_2^R .
$$
逐键微分流权，由第一、第二轴交换，
$$
       U_R(z)=\frac{\beta_c}{q_R} E[J(z) B_1^R],\qquad
       u_R(t)=\frac{\beta_c}{2q_R}
                          \sum_{x\in\mathbb Z^2}E[J(x,t) Z_R].       \tag{2}
$$
第一式的远端在 $|z|\gg R$ 处用三次壳上盖加偶混合，求和绝对收敛。两根固定在第一轴，第二、三轴的总键重相同。更精确地对无迹组合求和后交换第二、三轴，$D=P_3-(P_1+P_2)/2$ 的总响应恰为 $J$ 的 $-1/2$。故由[总键重 (5)](transport.md)，
$$
       \sum_t u_R(t)
           =-\beta_c l_D\,\frac{R(q_{R+1}-q_{R-1})}{2q_R}
                                      +O(R^{-\epsilon}).           \tag{3}
$$
这给总量的正上下界。在 $X_R\Rightarrow X$ 时，右边趋于 $-\beta_c l_D K_X'(1)$，由原格磁差分上盖和插值。特别各分量的未扣均值没有分开在全空间取和。

## 大高度的严格正尾

存在固定 $L_0$ 使
$$
 \boxed{\qquad
          c R^3 |t|^{-4}\le u_R(t)\le C R^3 |t|^{-4}
                                    \qquad(|t|\ge L_0 R)
 \qquad}                                                            \tag{4}
$$
对一切充分大偶数 $R$ 成立。在 $Z_R$ 的四个位置取互离的小立方壳，将每个磁点代换成同一平移的壳代表，取立方群相容的方盒，整体上确界至多 $C q_R$。关于两张斜镜各奇且交换斜轴偶。按[固定定标 (2)](unit.md)，对 $d\ge C_0R$，存在实数 $\lambda_R$ 使
$$
     \|Q_d(Z_R-\lambda_R J)\|_\infty
                         \le C q_R (R/d)^{3+\delta},
                       \qquad |\lambda_R|\le C q_R R^3 .
$$
上确界版再留固定倍率缓冲。$Q_d$ 读距原点至少 $d$ 的外资料，故左边也适用于未替换的 $Z_R$。沿 $X_R\Rightarrow X$，
$$
             \frac{\lambda_R}{R^3 q_R}\longrightarrow
                          -\frac{c(X)}{2l_D}>0 .
$$
事实上同距 $L R e_3$ 的 $J$ 配对，除以 $J$ 的相应自配对及 $R^3 q_R$。先固定 $L$ 传连续极限，再送 $L\to\infty$，原格及连续两个端点的相对加性误差各为 $O(L^{-\delta})$，由[双磁系数 (2)](shear.md)及同稿剪切下盖。$J\sim-l_D (T_{11}-T_{22})$，而 $Z_R/q_R$ 的远端系数为 $c(X)(T_{11}-T_{22})/2$。最后用[系数的严格负号][seven]。紧性给共同下盖。

于是在 (2) 第二式两端分别用分离壳预测，逐站误差上盖
$C R^{3+\delta} (|t|+|x|)^{-6-\delta}$。主项求和为
$\beta_c\lambda_R S_J(t)/(2 q_R)$，$S_J(t)\asymp |t|^{-4}$，从而得 (4)。特别二次矩除以 $R^2$ 后，$|t|>LR$ 的尾至多 $C/L$，并且当 $L\ge L_0$ 时至少 $c/L$。这只是在先换 $Z_R$ 后的上盖，不宣称 $t^2 U_R(z)$ 逐站绝对可和。

## 比值极限

沿 $X_R\Rightarrow X$，
$$
 \begin{aligned}
     R^{-2}\sum_t t^2 u_R(t)
                &\longrightarrow \beta_c l_D
                            \int_{\mathbb R} t^2 S_X(t;1)\,dt,\\
      M_R&\longrightarrow
              \tfrac16-\frac{I_{1,X}(1)}{-K_X'(1)} .
 \end{aligned}                                                       \tag{5}
$$
$S_X(t;1)=-\int_{\mathbb R^2}
   \langle (T_{11}-T_{22})(x,t) X(-e_1/2)X(e_1/2)\rangle\,d^2x$。
$I_{1,X}$ 为[首个调和矩][moment]。

在固定分离紧集使用[固定定标 (1)](unit.md)及磁腿壳。距任一根 $d\ll R$ 的环带内，$J$ 和近磁点先在各自小壳上代换，乘积振幅至多 $C d^{-3}g_d$，翻号奇。另一端在 $R$ 的小固定倍壳上代换，用相对混合给额外 $C g_R/g_d$。故 $|U_R(z)|\le C(1+d)^{-3}$，有限格距的近端同样用有号混合。乘 $t^2/R^2$ 后，距根 $\le\delta R$ 的总费用至多 $C\delta^2$。无穷远在换向表达式 (2) 后用上一节的逐站界（含水平远端），高度和及横向共同远尾都受 $C/L$ 控制。连续极限同样可按交换两轴先换 $Z_R$ 对应的磁对差。由此得到第一式。第二式用[平面剪切 (1)][moment]与 (3)，常数 $\beta_c l_D$ 消去。

若 (1) 的下极限条件成立，则每个实际切线满足 $I_{1,X}(1)\le0$。偶数距离已包含全部切线，因有界格距误差与单位比均可消去。按[一阶调和矩判据 (1)–(2)][criterion]，此即足以获得完整 C，保留该稿的选择、模算子与单磁谱等候选。反之有 C 则全部实际归一切线相同且固定，分离迹为零。由[调和矩的分离公式 (1)][harmonic]，$I_{1,X}=0$，得 (1)。若 C 失败，必存在一列 $M_R$ 比 $1/6$ 小固定正常数。大高度正尾没有排除这一种偏差。

[seven]: ../20261211-conformal-locality/escape/far/seven.md
[moment]: ../20261211-conformal-locality/midpoint/shear.md
[harmonic]: ../20261211-conformal-locality/midpoint/harmonic.md
[criterion]: ../20261211-conformal-locality/escape/length/average.md
