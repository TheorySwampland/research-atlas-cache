# 实验室质量型的纵向对角

承[不同纵段 (1)–(4)](split.md)及其候选前提。另取下述内部表示输入，特别要求当前子空间有全部有限横读数以及宏观纵位的分解。这里将原轴的保图估计传至加了纵窗的剖面，恢复双交换子对纵窗的乘法性。零质量端不需除以 $M$。

## 输入

在能量紧空间中取对平移和[慢纵测度 (2)](slow.md)约化的子空间
$$
       L^2(db\,dk/b;\mathcal K),\qquad
          2ba=k^2+M^2,\quad b>0,\quad Y=i\partial_k .
$$
内部正算子值概率测度 $\rho(d\zeta,dx)$ 的全部读数对易，横边际为 $\mu$。慢纵测度在这个子空间上的作用写作
$$
        \rho_{\rm lab}(F)=b\int F(\zeta/b,Y+x)\rho(d\zeta,dx).
                                                                    \tag{1}
$$
取强连续酉群 $U_t$ 与 $M$ 强对易，并使
$$
       U_t\rho(F)U_t^*=\rho\big(F(\zeta,x-t\zeta)\big).
$$
使用的是内部 $\zeta=b\xi$，因而上式没有额外的 $b$。需要原轴上实窗 $g=\cos(qx),\sin(qx)$ 的估计
$$
      \|M e^{it\mu(g)}v\|\le\|Mv\|+ |tq|\|v\|,
                     \qquad v\in\mathcal V=\operatorname{Dom}M .     \tag{2}
$$
原切线由 02 [内部型 (1)–(2)][internal]得到 (2)，在约化的有限能量序列空间上也只须下半连续性。确实先取共同质量带代表，输出以 $M\wedge L$ 测，送列极限再送 $L\to\infty$，最后在输入的质量图用共同质量带穷尽。此处不要求原轴双交换子严格等号在极限上成立。

记 $T_\chi(f)=\rho(\chi(\zeta) f(x))$，对内部自伴保图乘子 $A,C$ 取
$$
       \Gamma_M(A,C)=\tfrac12[A,[M^2,C]] .
$$
在 $\mathcal V$ 上按 $\langle Mv,Mw\rangle$ 的四个配对读取。因两乘子对易，$A,C$ 对称可换。复窗以下按双线性延伸。定义
$$
       \Gamma_{\rm lab}(T_\chi(f),T_\psi(g))
           =\Gamma_M(T_\chi(f),T_\psi(g))
                        +T_\chi(f')T_\psi(g').
$$
本页所有型等式均在内部 $\mathcal V$ 的两槽上成立。

## 结论

取 $\chi,\psi,f,g$ 为 Schwartz 窗。允许其中的纵窗为常数一。则
$$
 \boxed{\quad
      \Gamma_{\rm lab}(T_\chi(f),T_\psi(g))
              =\Gamma_{\rm lab}(T_{\chi\psi}(f),T_1(g)).
       \quad}                                                       \tag{3}
$$
特别地，取 $l\in C_c^\infty(\mathbb R)$ 实，在零点附近 $l(x)=x$，$l_R(x)=R l(x/R)$，则
$$
 \boxed{\quad
    \Gamma_M(T_\chi(l_R),T_\chi(l_R))
       =\Gamma_M(T_{\chi^2}(l_R),T_1(l_R))
         +T_{\chi^2}(l_R')\,T_1(l_R')- T_\chi(l_R')^2 .
       \quad}                                                       \tag{4}
$$
最后两项强趋于 $\rho(\chi^2)-\rho(\chi)^2$。第一项是与原轴同一枚大窗的交叉项，(4) 并未将它直接置零。式中没有损失一个绝对常数，也没有把纵窗先取条件期望再平方。

## Fourier 保图

用 $f(x)=\int\widehat f(q)e^{iqx}\,dq$，写
$$
             W_0(f)=\|\widehat f\|_1,\qquad
             W_1(f)=\int |q|\,|\widehat f(q)|\,dq .
$$
常数一用单位点质量的全变差。对 $v\in\mathcal V$ 有
$$
 \boxed{\begin{aligned}
  \|M T_\chi(f)v\|
      &\le C W_0(\chi)\big(W_0(f)\|Mv\|+W_1(f)\|v\|\big),\\
  |\langle v,i[M^2,T_\chi(f)]v\rangle|
      &\le C W_0(\chi)W_1(f)\|Mv\|\|v\| .
 \end{aligned}}                                                     \tag{5}
$$
后一式只对实窗使用即可。确实以固定光滑紧支函数在 $[-1,1]$ 等于恒等，用 Fourier 积分于 $\mu(g)$ 的谱演算，(2) 给 $\|M\mu(g)v\|\le C(\|Mv\|+|q|\|v\|)$。对相位在质量图求导时可用此上盖作指数级数。由 (2) 先平方再取两侧导数，得 $i[M^2,\mu(g)]$ 的对角配对至多 $2|q|\|Mv\|\|v\|$。取余弦和正弦组合，便得到相应复指数的两项上盖。

对 $q\ne0$ 有
$$
      \rho(e^{i\lambda\zeta+iqx})
            =U_{-\lambda/q}\mu(e^{iqx})U_{-\lambda/q}^* .
$$
此式点态成立，对 $\lambda,q$ 取 Fourier 积分即可，$\lambda/q$ 没有代价。因 $\rho$ 是有界测度的正算子值版本，指数读数强连续。质量图上的积分也可先乘 $M\wedge L$ 验证，利用闭性再放开 $L$。对交换子，以固定 $v$ 配对，带截断后用支配收敛。以上给 (5)。纯纵窗 $\rho(\chi)$ 可用 $f(x)=f_0(x/R)$，$f_0(0)=1$，$R\to\infty$，由强收敛与 (5) 给质量图弱收敛。此时 $W_1(f)=O(R^{-1})$，故 $\rho(\chi)$ 实际与 $M$ 强对易。取 $\chi$ 的有界 Borel 演算和单调类也保留该结论。

注意 $W_1(l_R)$ 与 $R$ 无关，但 $W_0(l_R)$ 为 $O(R)$。故只从 (5) 首行不能推断 $T_\chi(l_R)$ 在质量图上一致有界。

## 分离的纵窗

先取 $\chi,\psi\in C_c^\infty$ 支在严格分离的两个区间。将 $F(\xi,y)=\chi(\xi) f(y)$ 和 $G(\xi,y)=\psi(\xi)g(y)$ 代入 (1)。$b$ 在任意正紧带，(5) 对 $f(Y+\,\cdot\,)$ 的上盖不随 $Y$ 变，且 $W_0(\chi(\cdot/b))$ 不依赖 $b$。因此两个测度窗都保持 $\sqrt a$ 图。具体地，$Y$ 表示下 $k=-i\partial_Y$，对乘子求一次弱导数只需将 $f$ 换为 $f'$。内部质量部分直接用 (5) 在 $Y$ 积分。

在此约化子空间上使用[不同纵段 (4)](split.md#有型域时的交叉项)。该稿仅须约化后的保图，因 (1) 的有侧对易可直接限制到本页的子空间。除去外面的两个 $b$ 系数，再用 $2ba=M^2+k^2$。二阶导数项的半个双交换子为两个一阶导数的乘积。因此在 $b,Y$ 的积分中有
$$
 \Gamma_{\rm lab}\big(T_{\chi(\cdot/b)}(f(Y+\,\cdot\,)),
                    T_{\psi(\cdot/b)}(g(Y+\,\cdot\,))\big)=0 .
$$
严格地说，先用内部固定两槽乘 $b,Y$ 的任意光滑紧支外因子测试。扣去 $k^2$ 所得表达不含外因子导数。由 (5) 和 Fourier 一次范数下的缩放、平移连续性，各乘子在 $\mathcal V$ 算子范数连续，故上述配对对 $b>0,Y$ 每点为零。取 $b=1,Y=0$ 得两纵窗分离时 (3) 左侧为零。没有在连续谱上选择质量点。

## 排除纵向导数项

固定 $f,g$ 和内部测试两槽。以 $B(\chi,\psi)$ 表 (3) 左边的标量配对。由 (5) 得
$$
                 |B(\chi,\psi)|\le C W_0(\chi) W_0(\psi) .          \tag{6}
$$
它给出 $\mathbb R^2$ 上的分布 $K$，且作用在一般 Schwartz 函数 $h$ 上也有 $|K(h)|\le C\|\widehat h\|_1$。具体以纵窗 $e^{i\lambda\zeta}, e^{i\tau\zeta}$ 的两项读数作为有界 Fourier 核作积分。其弱可测性由 (5) 证明中指数读数和质量截断给出。用分离窗及小矩形上的 Fourier 展开，$K$ 支在 $\zeta_1=\zeta_2$。

对任意紧支光滑 $h$，
$$
          t\longmapsto K(e^{it(\zeta_1-\zeta_2)}h)
$$
是有界多项式，故为常数。确实对 $h$ 所在的稍大紧盒取分布阶数 $m$，则 $(\zeta_1-\zeta_2)^{m+1}K=0$ 于该盒。这个消去可直接乘宽度 $\epsilon$ 的对角截断，至 $m$ 阶导数上盖为 $O(\epsilon)$。故上述函数的 $m+1$ 阶导数恒零。有界性来自 Fourier 一次范数在调制下不变。因此 $(\zeta_1-\zeta_2)K=0$。若两份紧支光滑测试在对角上取值相同，其差可除以 $\zeta_1-\zeta_2$，于是给相同结果。

特别取实紧支光滑 $\eta$ 在零附近为一。对紧支光滑 $\chi,\psi$，$R$ 充分大时
$$
          B(\chi,\psi)=B(\chi\psi,\eta(\cdot/R)).
$$
$T_{\eta(\cdot/R)}(g)$ 强趋 $T_1(g)$，由 (5) 在 $\mathcal V$ 上取值弱收敛。四个配对中只变化这一枚乘子，与固定保图乘子的复合也允许取图弱极限。故得 (3)。一般 Schwartz 纵窗按截断在 $W_0$ 逼近。若一个纵窗恒一，用同一图弱极限或交换两槽即可。两枚都恒一时式子已相同。

**范围。** 这里恢复的是实验室型的纵向乘法性，不是整个 $\Gamma_M$ 的对角支撑。内部型中精确扣除的乘积即使对分离纵窗也不必为零。$R\to\infty$ 时要进一步恢复 (4) 的第一项及无界相位的能量，尚须额外的图或型论证。

[internal]: ../../20261211-ising-c4-02-entropy/review/internal.md
