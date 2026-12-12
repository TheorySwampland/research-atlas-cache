# 零长度部分给出横向白噪声的 Weyl 代数

固定一枚实际磁切线，用[单段二次余量 (1)](increment.md)、[有序横窗 (1)](../midpoint/tilt.md)、[真空积 (1)–(3)](product.md)及各自的候选前提。记 $D=\mathbf1_{\{b>0,\Lambda=0\}}$，$D_I=\mathbf1_{Y\in I}D$。在一粒子空间
$$
        \mathcal K_0=D\mathcal H
         =L^2(\mathbb R_+\times\mathbb R,db\,dY/b;\ker\Lambda)
$$
中，最后的 $\ker\Lambda$ 指内部空间的零长度部分，外测度常数吸收入等距。此处称一粒子只因下述 Fock 表示，未断言它对完整 Poincaré 群不变。$Y$ 是横向位置，$b$ 是纵向动量。

## 结论

存在保真空等距
$$
       \mathscr I:\Gamma_{\rm s}(\mathcal K_0)\longrightarrow\mathcal H
$$
在一粒子层是恒等嵌入。在整个 $\mathcal H$ 上有两份 Weyl 表示 $W^\pm(x)$。各自的参数先取相应实楔空间的纵移之并，另有[能量稿 (1)](energy.md)给出的加权空间 $\mathcal T$。表示在各个固定实楔中按 Hilbert 范数强连续，在 $\mathcal T$ 中按加权范数强连续，且满足
$$
 \boxed{\begin{aligned}
    W^\pm(x) W^\pm(y)&=e^{-i\Im\langle x,y\rangle}W^\pm(x+y),\\
    W^\pm(x)\mathscr I&=\mathscr I W_{\rm Fock}(x),\\
    V_g W^\pm(x) V_g^*&=W^\pm(e^{ibg(Y)}x)
                     &&(g\text{ 有界连续实剖面}),\\
    W^+(x)&\in N_I^+
                     &&(x\in D_I K(W)),\\
    W^-(x)&\in N_I^-
                     &&(x\in D_I K(W')) .
 \end{aligned}}                                                      \tag{1}
$$
$W_{\rm Fock}(x)\Omega=\mathfrak e(ix)$，其中 $\mathfrak e(z)$ 为归一化指数向量，内积第二槽线性。闭区间 $I$ 可无界。特别是对中心横向位置不交的两窗，Weyl 代数有真空独立乘积。$K(W')$ 表对楔实空间。下文先证正侧，负侧由楔的模共轭给出。

## 等距

取有序闭区间上横向支撑分离的一粒子向量 $x_1,\ldots,x_l$，允许区间共用端点。将 Fock 中这一组向量的乘积送至[真空积 (2)](product.md)的等距像。这里 Fock 乘积按每段中只有一粒子理解，即 $\sqrt{l!}$ 乘对称化的普通张量积。换序或换侧不改变像。

分割细化时定义相容。每份向量按横向位置分段，处于子段的向量可用子段 $N_J^+$ 的真空波逼近，而 $N_J^+$ 包含在父段的代数中，不用改变有界逼近。因而对细化后的单项，父段的乘积像就是子段的乘积像。空白段添真空即可。任意有限表可取共同细分，比对内积时不同占用状态在对应的乘积空间中正交。这给等距。横坐标相等的对角集在有限次 $dY$ 的乘积下为零，故上述向量张成在每个粒子层稠密，得到 $\mathscr I$。任一 $V_g$ 按[真空积 (2)](product.md)在该等距像上给出 $e^{ibg(Y)}$ 的第二量子化。推进对各段的代数作自同构，模共轭交换侧别，也都按各因子作用。

## 单指数的真空极限

先取有界 $I$ 和[纵向导数稿 (4)](diagonal.md)中 $A\in\mathcal A$。令
$$
   x=D_I A\Omega,\qquad x_J=D_J A\Omega,\qquad
   X_J=X_J(A),\qquad S_n=S_n(A).
$$
则
$$
                   e^{i S_n}\Omega\longrightarrow
                                      \mathscr I\mathfrak e(ix).   \tag{2}
$$
各段对易，故左边是各段 $e^{iX_J}\Omega$ 的真空积。右边由各段的真空和单粒子部分
$$
                       w_J=e^{-\|x_J\|^2/2}(\Omega+i x_J)
$$
的乘积逼近。事实上 Fock 侧每段占用至少两粒子的平方误差至多 $C\|x_J\|^4$，总和趋零，由等距可传回物理空间。

记 $u_J=e^{iX_J}\Omega$，$s_J=\|X_J\Omega\|^2$。由[单段余量 (1)](increment.md)，
$$
 \begin{aligned}
     &\sum_J\|X_J\Omega-x_J\|^2\to0,\qquad
     \sum_J\|X_J^2\Omega\|^2\to0,\\
     &\sum_J s_J\le C,\qquad \sup_J s_J\to0,\qquad
              \sum_J|s_J-\|x_J\|^2|\to0 .
 \end{aligned}                                                       \tag{3}
$$
由谱 Taylor 余量，$\|u_J-\Omega-i X_J\Omega\|\le\|X_J^2\Omega\|/2$。真空系数减去 $1-s_J/2$ 的误差至多 $C\|X_J\Omega\|\|X_J^2\Omega\|$。所以
$$
      \sum_J\|u_J-w_J\|^2\to0,\qquad
      \sum_J|\langle\Omega,u_J-w_J\rangle|\to0 .
$$
再用 $\sum_J\|w_J-\Omega\|^2\le C$，得 $\sum_J|1-\langle w_J,u_J\rangle|\to0$。取乘积即证 (2)。这一步保留了真空系数的绝对误差，避免逐段的小相位相加。

因为 $e^{\pm iS_n}\in N_I^+\subset\mathcal M$ 一致有界，(2) 对正负号都成立，故在稠密集 $\mathcal M'\Omega$ 上强星收敛，极限是 $N_I^+$ 中的酉，记作 $W^+(x)$。其值只依赖 $x$，由真空分离性。若 $x_j$ 为这类向量且在 $\mathcal K_0$ 收敛，则相应酉和伴随的真空波均收敛，可再用同一论证。按[实稠密性 (4)](diagonal.md)，得到全部 $x\in D_I K(W)$ 上的 $W^+(x)$。对所有 $I$ 的相容性由真空分离性，取大段极限还给无界段和 $D K(W)$。

## 两个指数的乘积

当 $x=D_I A\Omega,\ y=D_I B\Omega$，$A,B\in\mathcal A$，写 $Y_J=X_J(B)$，$y_J=D_J B\Omega$。每一段
$$
      u_J=e^{iX_J}e^{iY_J}\Omega
$$
与
$$
       e^{-i\Im\langle x_J,y_J\rangle}
           e^{-\|x_J+y_J\|^2/2}(\Omega+i x_J+i y_J)
$$
的误差仍满足上节最后的两种和式。核对时，向量的一阶展开多出 $(e^{iX_J}-1)iY_J\Omega$，范数至多 $\|X_JY_J\Omega\|$，其平方和由[单段余量 (1)](increment.md)趋零。真空系数中多出的项是
$$
 \langle (e^{-iX_J}-1)\Omega,(e^{iY_J}-1)\Omega\rangle
             =-\langle X_J\Omega,Y_J\Omega\rangle+\epsilon_J,
             \qquad\sum_J|\epsilon_J|\to0 ,
$$
由各自的一阶向量余量与 (3) 用 Cauchy 即得。主项可将 $X_J\Omega,Y_J\Omega$ 换成 $x_J,y_J$，所以相加所得交叉相位恰如上式。取真空积及极限得
$$
       W^+(x) W^+(y)\Omega
                = e^{-i\Im\langle x,y\rangle}
                       \mathscr I\mathfrak e(i(x+y)).
$$
用真空分离性再用稠密性，给出 $D K(W)$ 上的 Weyl 律。相应指数向量的复线性张成在 Fock 空间中稠密，因为 $D K(W)$ 的复线性张成稠密于 $\mathcal K_0$。例如把任意有限列实向量乘实参数代入未归一的指数向量，逐参数微分可得其对称乘积。因此第二行交织也成立。

## 从半轴到全轴

对 $t\ge0$，$U(t)=e^{itb}$ 给向内楔平移，且 $U(t)x\in D K(W)$ 若 $x$ 在该实空间。按 $\mathscr I$ 的交织和真空分离性，
$$
         U(t)W^+(x)U(-t)=W^+(U(t)x) .
$$
于是用共轭把定义延到 $\bigcup_{t\in\mathbb R} U(t)D K(W)$，各实空间嵌套，Weyl 律和交织皆成立。该并在 $\mathcal K_0$ 实稠密。确实对其闭包取内积虚部的正交补，落在所有 $U(t)D K(W')$ 内，其中 $D$ 与楔模群及模共轭对易。这个交为零，可用[交代数稿 (3)–(4)](algebra.md#交代数的反向包含)取常数剖面和反射。对实空间的单位向量只须把 (3) 中右端的算子范数换成向量范数，因为实空间的 Tomita 算子固定该向量。

给出强连续延拓时还须核对整个 $\mathcal H$ 上的收敛。若 $x_j\to0$，$x_j\in U(t_j)D K(W)$ 且 $t_j$ 没有共同下界，仅凭 $W^+(x_j)\Omega\to\Omega$ 不足。下页的[纵向能量估计](energy.md)先对纵向导数测试完成这一延拓，并说明可直接得到的连续性范围。在此之前，(1) 的完整 Hilbert 空间版本只取上述嵌套并。对有界剖面 $g$，$V_g$ 把任一纵移的楔代数送入一个共同纵移的楔代数，在实空间及单点支撑上也同样。因而 (1) 第三行在该并上由真空分离和 $\mathscr I$ 的交织得到。负侧用 $J_W W^+(x)J_W$ 对应的参数 $-J_W x$，其余同理。
