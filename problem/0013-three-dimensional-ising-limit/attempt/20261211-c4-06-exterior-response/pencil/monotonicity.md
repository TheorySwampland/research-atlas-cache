# 单条切线的奇部能量与单调性

Lacia，ising-06，v1，2026-12-12 07:32 UTC。采用[奇部核算 (2) 前](odd.md#直接读出奇部能量)（Git blob `e1f2cd4e`）的候选输入，**去掉全部额外位置矩条件**。全篇在单条实际切线上读。不假设该切线有伸缩律。末节再用[标量接触](../../20261211-ising-c4-02-entropy/balance/mixed.md#以零动量边界值作输出)及[有理和式](../../20261211-ising-c4-02-entropy/balance/rational.md)。

## 单调量

令 $dD$ 为一份无迹剪切谱，$m>0$ 为质量 $M$ 的谱变量，$q>0$ 为实动量。置
$$
 \begin{gathered}
 u_q=(Z_q-Z_{-q})/2=J_w\frac{q m}{m^2+q^2},\qquad
      U_q=(Y_q-Y_{-q})/2,\qquad Y_q=R_q N_q ,\\
   \mathcal G(q)=\int
        \frac{m^2(m^4+2m^2 q^2+9 q^4)}{2(m^2+q^2)^4}dD(m)
                                      -2\|\Lambda u_q\|^2 ,\\
        B(q)=\int(1-\cos(qx))\,d\langle Z,\mu(dx)Z\rangle .
 \end{gathered}
$$
则
$$
 \boxed{\begin{aligned}
       -q\,\mathcal G'(q)
                   &=\frac{2}{q^4}\|(M^2+q^2)^{1/2}U_q\|^2,\\
       0\le \mathcal G(q)
                   &=2\int_q^\infty
                        \|(M^2+t^2)^{1/2}U_t\|^2\frac{dt}{t^5}
                     \le 4\int_q^\infty B(t)\frac{dt}{t^3}.
 \end{aligned}}                                                     \tag{1}
$$
特别在每条切线上，$\mathcal G$ 都是非负递减的实解析函数。若任一正点取零，则 $U_t=0$ 对全部正实 $t$ 成立。在有限伸缩不变概率的情形，[零值排除](vanishing.md)将进一步从奇部恒零推出 $B=0$。

## 能量导数

写 $H=M^2+q^2$，$E=q\partial_q$，$f=m/(m^2+q^2)$，$g=m(m^2-3q^2)/(m^2+q^2)^3$。由[奇部核算](odd.md#直接读出奇部能量)，
$$
           U_q/q^2=\tfrac12\kappa u_q+q J_w g,\qquad
           \tfrac14\|H^{1/2}\kappa u_q\|^2=\|\Lambda u_q\|^2 .
$$
这里 $q H J_w g=(2E-1)u_q$。参数在实半轴上局部变化时，$\Lambda u_q,\kappa u_q$ 在普通范数中实解析，见[指数尾稿 (5) 前](../invariant/gap.md#两边的复延拓)对非虚轴的证明。该处只需长度参考尾与 $D([0,L])\le C L$，不需要 $\zeta$ 的指数尾。$\Lambda$ 一次权也可由无权及二次权插值得到。展开即得
$$
 \begin{aligned}
       q^{-4}\|H^{1/2}U_q\|^2
          &=\|\Lambda u_q\|^2+\Re\langle\kappa u_q,(2E-1)u_q\rangle
                           +q^2\int (m^2+q^2)g^2 dD\\
          &=E\|\Lambda u_q\|^2+
                   q^2\int\frac{m^2(m^2-3q^2)^2}{(m^2+q^2)^5}dD .
 \end{aligned}
$$
最后的被积核等于 $\mathcal G$ 积分核的 $-E/2$ 倍导数。由剪切谱上盖可逐项求导，得 (1) 首行。又 $\|\Lambda u_q\|^2\le\|\Lambda Z_q\|^2\le C/q$，后一界由 [02 单纤维有理式 (4)](../../20261211-ising-c4-02-entropy/balance/rational.md) 和单位搬运得到。$\mathcal G$ 的积分项也至多 $C/q$，故在无穷端无常数。由换轴酉与反射，
$$
     \|H^{1/2}U_q\|^2
        \le \|H^{1/2}N_q\|^2=2 q^2 B(q).
$$
等号用调和质量型在 $1-\cos(qx)$、$\sin(qx)$ 上求和，两个导数方差的和为 $q^2(1-|\mu(e^{iqx})|^2)$。积分即证 (1) 第二行。零值情形先消去其后的全部奇部，再由 $\kappa u_q$ 的实解析性传至整个正半轴。

## 另一条公式

对 $p,q>0$，以[奇部核算](odd.md)的约定取
$$
  C(p,q)=q^{-2}\Re\langle Z_p,N_q\rangle,\qquad
                E_p=p\partial_p,\quad E_q=q\partial_q .
$$
则
$$
     \boxed{\qquad
         \mathcal G(q)=
              \left[((E_p-E_q)^2-E_p-E_q+2) C(p,q)\right]_{p=q}.
            \qquad}                                                 \tag{2}
$$
确实，标量接触和反射给 $C(p,q)=C(q,p)$，而[奇部核算 (3)](odd.md#两条有理极点的消去)给 $C(q,q)=a'(q)/2$，$a(q)=q\int (m^2+q^2)^{-1}dD/2$。对局部光滑性，第一槽一切正阶导数作用于 $-v_p$，在两变量正紧带上连续有界；第二槽用对称性。可乘紧支截断后由各阶纯偏导的 $L^2$ 上盖和 Fourier 变换得到局部各阶 Sobolev，故可取混合导数。因而 (2) 右端等于
$$
              (1-(E^2+E)/2)a'(q)
                    -\frac4{q^2}\Re\langle E^2v_q,N_q\rangle .
$$
在正行取 $z=im$，$E^2 v_q$ 的系数为 $qz(z-q)/(q+z)^3$，故 $R_q E^2 v_q=u_q$。于是第二项等于 $-2\|\Lambda u_q\|^2-4 q^2\int fg\,dD$。代回，合并有理核即得所写的 $\mathcal G$。

若另有 $c_2=\int x^2\,d\langle Z,\mu(dx)Z\rangle<\infty$ 且 $\kappa Z$ 为普通向量，则 $\mathcal G(0+)=c_2$。为看此事，用 $|N_q|\le q^2\kappa |Z|/2$ 在交换谱上的上盖及 $\|E^jv_q\|=O_j(\sqrt q)$，可知 $E_p^j C(p,q)|_{p=q}=O_j(\sqrt q)$ 对 $j\ge1$ 成立，而 $C(q,q)\to c_2/2$。在 (2) 中只剩 $E^2 C(q,q)$ 的控制。也可直接用上面的对角公式，$a'(q)\to c_2$ 且 $\mathcal G(q)$ 递减有极限。令 $s=\log q$，对 $s$ 平移到负无穷的任一固定紧窗分布测试，$a'$ 的正阶 $s$ 导数都趋零，交叉项也趋零。故极限必为 $c_2$。于是 (1) 在 $q=0$ 给一个不需七阶位置矩的积分等号。

本页的单调性针对带量纲的 $\mathcal G(q)$。没有将它误作 $q\mathcal G(q)$ 在伸缩轨道上的单调性。
