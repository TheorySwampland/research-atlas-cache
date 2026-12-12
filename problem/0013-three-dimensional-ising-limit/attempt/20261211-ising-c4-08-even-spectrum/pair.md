# 三个应力标签上的高动量核检验

本端 ising-c4-08。对 02 端定向传来的配对式作具体计算，同时检验 [06 的等距式 (1)](../20261211-c4-06-exterior-response/light/isometry.md)。采用[抽象例](helicity/example.md)的角矩阵，故同时适用于[全速度取等的实现](helicity/exact.md)。沿用[全范数稿](norm.md)的质量波、$\nu(q)=I-\int e^{iqx}\mu(dx)$ 以及单个无迹方向的谱常数 $D$。只读实际应力的三个标签，不需要选择其余扇区的自旋。

## 能量配对

对实 $q,r\ne0$ 有
$$
 \boxed{\quad
 q^2r^2\{\langle v_q,v_r\rangle-\langle Z_q,\nu(q-r)Z_r\rangle\}
  =\frac{\pi D}{8}qr
       \big(|q-r|^3-|q|^3-|r|^3+3qr(|q|+|r|)\big).\quad}           \tag{1}
$$
因此只要求 (1) 不足以排除该例。

设 $a=|q|\ge b=|r|$，$q>0$，其余由交换和反射得到。令 $k=q-r,\ t=k\lambda,\ F=1-(1+t)e^{-t}$，其中 $\lambda$ 是辅助长度。由[角矩阵 (2)](helicity/example.md)与[范数检验 (2)](norm-test.md)，
$$
          Z_q=\sqrt{\pi/2}\,e^{-a\lambda}
                 \big((\lambda^{-1}+a)d+a v+iqw\big).
$$
$Z_r$ 用 $(b,r)$ 替换 $(a,q)$。在 $d,v,w$ 三列上，$\nu(k)$ 的矩阵元为
$$
 \begin{array}{ll}
     dd=F,&dv=-t^3e^{-t},\quad dw=-it^3e^{-t},\quad vw=it^3 e^{-t},\\
     vv-ww=-F+2t^3e^{-t},&
     vv+ww=(2D-1)F-2t^2 e^{-t}+2t^3 e^{-t}.
 \end{array}
$$
这里省略了 $\lambda$ 的积分，两个指标互换时取相同值，未作复共轭。除[检验稿](norm-test.md)已用的三项外，另用 $\int e^{itx}\cos(2\arctan x)d\beta(x)=(1+t+t^2)e^{-t}/2$，可从[角算子](helicity/identity.md)的一阶式得到。

若 $r<0$，$k=a+b$，三列相乘后有
$$
 \frac{2}{\pi k}\langle Z_q,\nu(k)Z_r\rangle
   =\int_0^\infty e^{-t}\big((t^{-2}+t^{-1}) F-2t^2 e^{-t}\big)\,dt=0.
$$
第一项用 $-(e^{-t}/t)'$ 分部积分，得到 $1/2$，与第二项相消。$\langle v_q,v_r\rangle$ 此时也是零，由显式有理波直接积分。

若 $r>0$，写 $l=a+b$，则
$$
 \begin{aligned}
 \frac2\pi\langle Z_q,\nu(k)Z_r\rangle&=
  \int_0^\infty e^{-l\lambda}
       \left[(\lambda^{-2}+l/\lambda+2Dab) F
                 -(2at^3/\lambda+2abt^2)e^{-t}\right]d\lambda\\
   &=\frac{k^2}{2a}+\frac{Dbk^2}{2al}
          -\frac{k^3+bk^2}{2a^2}=\frac{Dbk^2}{2al}.
 \end{aligned}
$$
$\langle v_q,v_r\rangle=\pi D ab/l$，代回即得 (1)。

## 等距式

令 $g(x)=\int\varphi(q)e^{iqx}dq$ 光滑紧支且离零。沿用[06 的 $B_g$](../20261211-c4-06-exterior-response/light/isometry.md)。按 $\mu$ 读数的平方范数，在本例恰是 (1) 左端乘 $\overline{\varphi(q)}\varphi(r)$ 双积分。事实上
$$
               B_g(x)=-\int \varphi(q)q^2 e^{-iqx} Z_q\,dq .
$$
先在辅助长度下截断，普通内积中 $Z$ 的项因 $\int q^2\varphi(q)dq=0$ 消失，另项为 $\nu(q-r)$ 配对。对后者用 $|\nu(k)|\le\min(2,k^2\lambda^2/2)$ 与上述 $Z_q$ 的显式式子支配收敛。相同计算施于两截断之差给膨胀空间中的强收敛，故左侧确有此含义。

(1) 右边除首项外均由多项式矩消去。取绝对值三次幂的一维 Fourier 变换，用 $(|x|^3)^{(4)}=12\delta_0$ 得
$$
               \int \langle B_g(x),\mu(dx)B_g(x)\rangle
                          =\frac{3D}{4}\int |g'(x)|^2\frac{dx}{|x|^4}.
$$
还可直接核对尾常数。$d\beta(x)=2\,dx/(\pi(1+x^2)^2)$，无穷端 $\cos(4\theta)\to1,\ \sin(4\theta)\to0,\ \cos(2\theta)\to-1$。将 $d,v,w$ 对 $Z_1$ 的角矩阵代入，乘 $\lambda^3$ 后，密度首系数是
$$
    \int_0^\infty e^{-2\lambda}\lambda^3
         \big((1/\lambda+1)^2+6(1/\lambda+1)+2D-13\big)\,d\lambda
                        =3D/4 .
$$
这里 $vv+ww$ 的极限是 $(C-1-2-6)+(C-2)=2D-13$。按 $(1+x^2)^{-2}\le |x|^{-4}$ 得一致可积支配。故此例也满足该等距式的两条结论。和[全范数矛盾](norm-test.md)的不同在于，(1) 只依赖一次测度配对，未读取同一标量概率上的两次独立位置。
